import re
import urllib.parse
from playwright.sync_api import sync_playwright
from openpyxl import Workbook
from openpyxl.styles import Font

def start_scraper(business, location, target_count=50):
    print(f"\nStarting Business Leads Scraper (Target: {target_count}+ leads)....")

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Business Leads"

    sheet.append([
        "Business Name",
        "Rating",
        "Category",
        "Address",
        "Phone Number",
        "Description"
    ])

    for cell in sheet[1]:
        cell.font = Font(bold=True)

    query = urllib.parse.quote(f"{business} {location}")
    search_url = f"https://www.google.com/maps/search/{query}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(search_url)

        # Handle cookie consent dialog
        try:
            page.locator("button:has-text('Accept all')").click(timeout=3000)
        except Exception:
            pass

        print("Waiting for search results feed...")
        try:
            page.wait_for_selector('div[role="feed"]', timeout=20000)
        except Exception:
            print("Error: Search feed timed out.")
            browser.close()
            return

        feed = page.locator('div[role="feed"]')

        # STEP 1: Collect unique place URLs by scrolling
        print("Collecting listing links...")
        place_urls = []
        same_count_ticks = 0

        while len(place_urls) < target_count:
            links = page.locator('a[href*="/maps/place/"]').all()
            for link in links:
                try:
                    href = link.get_attribute("href")
                    if href and href not in place_urls:
                        place_urls.append(href)
                except Exception:
                    pass

            print(f"Collected {len(place_urls)} / {target_count} place links...")

            if len(place_urls) >= target_count:
                break

            prev_count = len(place_urls)
            feed.evaluate('el => el.scrollBy(0, 4000)')
            page.wait_for_timeout(1500)

            if len(place_urls) == prev_count:
                same_count_ticks += 1
                if same_count_ticks >= 6:
                    print("Reached end of search results.")
                    break
            else:
                same_count_ticks = 0

        print(f"\nCollected {len(place_urls)} unique links. Extracting full lead details...\n")

        # STEP 2: Visit each place page directly for deep data extraction
        for i, url in enumerate(place_urls[:target_count], start=1):
            try:
                page.goto(url, wait_until="domcontentloaded")
                page.wait_for_timeout(2000)
            except Exception as e:
                print(f"[{i}] Failed to load link: {e}")
                continue

            main_pane = page.locator('div[role="main"]')

            # 1. Business Name
            business_name = ""
            try:
                h1 = page.locator('h1')
                if h1.count() > 0:
                    business_name = h1.first.inner_text().strip()
            except Exception:
                pass

            if not business_name:
                continue

            # 2. Rating
            rating = "N/A"
            try:
                rating_el = page.locator('div.F72A0d, span.ceA1da, div.fontBodyMedium span[aria-hidden="true"]').first
                if rating_el.count() > 0 and rating_el.inner_text().strip():
                    rating = rating_el.inner_text().strip()
                else:
                    star_el = page.locator('span[aria-label*="stars"]').first
                    if star_el.count() > 0:
                        aria = star_el.get_attribute("aria-label") or ""
                        rating = aria.split()[0]
            except Exception:
                pass

            # 3. Category
            category = "N/A"
            try:
                cat_btn = page.locator('button[jsaction*="category"]').first
                if cat_btn.count() > 0:
                    category = cat_btn.inner_text().strip()
            except Exception:
                pass

            # 4. Address
            address = "N/A"
            try:
                addr_btn = page.locator('button[data-item-id="address"]').first
                if addr_btn.count() > 0:
                    aria = addr_btn.get_attribute("aria-label") or ""
                    clean_addr = aria.replace("Address: ", "").strip()
                    address = clean_addr if clean_addr else addr_btn.inner_text().strip()
            except Exception:
                pass

            # 5. Phone Number (Button Selector + Full Page Regex Fallback)
            phone_number = "N/A"
            try:
                phone_btn = page.locator('button[data-item-id^="phone:tel:"], button[aria-label*="Phone:"]').first
                if phone_btn.count() > 0:
                    aria = phone_btn.get_attribute("aria-label") or ""
                    clean_phone = aria.replace("Phone: ", "").strip()
                    phone_number = clean_phone if clean_phone else phone_btn.inner_text().strip()
            except Exception:
                pass

            # Deep regex scanning across detail pane text if phone button was missing
            if phone_number == "N/A":
                try:
                    pane_text = main_pane.inner_text()
                    phone_matches = re.findall(r'(?:\+?\d{1,4}[\s\-]?)?\(?\d{2,5}\)?[\s\-]?\d{3,4}[\s\-]?\d{3,4}', pane_text)
                    for match in phone_matches:
                        digits = re.sub(r'\D', '', match)
                        if 8 <= len(digits) <= 13:
                            phone_number = match.strip()
                            break
                except Exception:
                    pass

            # 6. Description (Editorial Summary -> Highlight Quote Fallback)
            description = "N/A"
            try:
                # Priority 1: Official Editorial/Business Summary
                desc_el = page.locator('div.PYvA3b, div.m6QE2c.A233ed, div.We33eb, div.fontBodyMedium span').first
                if desc_el.count() > 0 and len(desc_el.inner_text().strip()) > 15:
                    description = desc_el.inner_text().strip()
                
                # Priority 2: Popular Review Quote Snippet
                if description == "N/A":
                    quotes = page.locator('span.wiI7pd, div.My4S3d').all()
                    for q in quotes:
                        q_text = q.inner_text().strip()
                        if len(q_text) > 15:
                            description = f'"{q_text}"'
                            break
            except Exception:
                pass

            print(f"[{i}/{len(place_urls)}] {business_name}")
            print(f"   Rating:   {rating}")
            print(f"   Category: {category}")
            print(f"   Address:  {address}")
            print(f"   Phone:    {phone_number}")
            print(f"   Desc:     {description}\n")

            sheet.append([
                business_name,
                rating,
                category,
                address,
                phone_number,
                description
            ])

        browser.close()

    # Excel Column Formatting
    sheet.column_dimensions["A"].width = 35
    sheet.column_dimensions["B"].width = 10
    sheet.column_dimensions["C"].width = 20
    sheet.column_dimensions["D"].width = 45
    sheet.column_dimensions["E"].width = 25
    sheet.column_dimensions["F"].width = 50

    workbook.save("dentist_leads.xlsx")
    print("Excel file saved successfully as 'business_leads.xlsx'")

if __name__ == "__main__":
    start_scraper("Gym", "London Bridge", target_count=50)