import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

OUT = "Data Files/Test_Scenario_Swing.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
MODULE_FILL = PatternFill("solid", fgColor="D9E1F2")
WHITE_BOLD = Font(bold=True, color="FFFFFF", size=11)
BOLD = Font(bold=True, size=11)
WRAP_TOP = Alignment(horizontal="left", vertical="top", wrap_text=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

HEADERS = [
    "No", "Scenario ID", "Module / Menu", "Test Scenario Title",
    "Precondition", "Test Steps", "Test Data Reference",
    "Expected Result", "Automation Status",
]

# Column widths
WIDTHS = [5, 14, 18, 32, 30, 60, 22, 45, 16]

# Each scenario: (id, module, title, precondition, steps[list], data_ref, expected, status)
SCENARIOS = [
    # ───────────────────────── MENU HOME — SEARCH ─────────────────────────
    ("TC_HOME_001", "Home", "Search Driving Range and open details",
     "User is logged in and on the Home menu.",
     ["1. Tap the Home menu.",
      "2. Tap the country selector and choose the country.",
      "3. Tap the search bar.",
      "4. Type the driving range name in the search field.",
      "5. Tap the matching result from the search list."],
     "Homepage sheet, search keyword = driving range name",
     "Driving range details page is displayed and the title matches the searched driving range name.",
     "Covered (Automated)"),

    ("TC_HOME_002", "Home", "Search Virtual Golf and open details",
     "User is logged in and on the Home menu.",
     ["1. Tap the Home menu.",
      "2. Tap the country selector and choose the country.",
      "3. Tap the search bar.",
      "4. Select the Virtual Golf filter / tab.",
      "5. Type the virtual golf venue name.",
      "6. Tap the matching result from the search list."],
     "Homepage sheet, search keyword = virtual golf name",
     "Virtual golf details page is displayed and the title matches the searched venue name.",
     "Covered (Automated)"),

    ("TC_HOME_003", "Home", "Search Golf Course and open details",
     "User is logged in and on the Home menu.",
     ["1. Tap the Home menu.",
      "2. Tap the country selector and choose the country.",
      "3. Tap the search bar.",
      "4. Select the Tee Time / Golf Course filter.",
      "5. Type the golf course name.",
      "6. Tap the matching result from the search list."],
     "Homepage sheet, search keyword = golf course name",
     "Golf course details page is displayed and the title matches the searched golf course name.",
     "Covered (Automated)"),

    ("TC_HOME_004", "Home", "Search Event and open details",
     "User is logged in and on the Home menu.",
     ["1. Tap the Home menu.",
      "2. Tap the country selector and choose the country.",
      "3. Tap the search bar.",
      "4. Select the Event filter / tab.",
      "5. Type the event name.",
      "6. Tap the matching result from the search list."],
     "Homepage sheet, search keyword = event name",
     "Event details page is displayed and the title matches the searched event name.",
     "Covered (Automated)"),

    ("TC_HOME_005", "Home", "Search Marketplace item and open details",
     "User is logged in and on the Home menu.",
     ["1. Tap the Home menu.",
      "2. Tap the country selector and choose the country.",
      "3. Tap the search bar.",
      "4. Select the Marketplace filter / tab.",
      "5. Type the marketplace item / product name.",
      "6. Tap the matching result from the search list."],
     "Homepage sheet, search keyword = marketplace item name",
     "Marketplace item details page is displayed and the title matches the searched item name.",
     "Covered (Automated)"),

    # ──────────────── MENU BOOK TEE TIME — STANDARD BOOKING ────────────────
    ("TC_TEE_001", "Book Tee Time", "Navigate to golf course details from Book Tee Time and verify page elements",
     "User is logged in.",
     ["1. Tap the Book Tee Time menu.",
      "2. Verify the Explore page is displayed.",
      "3. Search for the golf course by name.",
      "4. Tap the matching result to open the golf course details page.",
      "5. Verify the following elements are present: back arrow button, share button, image slideshow, golf course name, calendar, session list, and time slots per session."],
     "Book Tee Time sheet, golf course name",
     "Golf course details page loads with all expected elements visible: back arrow, share, image slideshow, golf course name, calendar, sessions, and time slots.",
     "Covered (Automated)"),

    ("TC_TEE_002", "Book Tee Time", "Standard Booking — Host books a tee time using Swing credits and pays (host only)",
     "User is logged in and has sufficient Swing credits and a valid payment method.",
     ["1. Tap the Book Tee Time menu and open the golf course details page.",
      "2. Select a date from the calendar and a session.",
      "3. Choose an available time slot.",
      "4. Tap Book Tee Time.",
      "5. Choose Standard Booking.",
      "6. Change/select the promo for the host.",
      "7. Enable Use Swing Credits and confirm credits are deducted from the host price.",
      "8. Select a payment method.",
      "9. Tap Pay Now.",
      "10. On the Confirmed Booking page, note the booking code, then tap Finish.",
      "11. App navigates to the Activity menu.",
      "12. Verify the booking appears in Activity with the same booking code shown on the Confirmed Booking page."],
     "Book Tee Time sheet, course/date/session/slot/promo/payment",
     "Booking is created successfully. Swing credits reduce the host price, payment succeeds, Confirmed Booking page shows a booking code, and the same booking code is found in the Activity menu.",
     "Covered (Automated)"),

    ("TC_TEE_003", "Book Tee Time", "Standard Booking — Host adds Swing players and pays (up to 3 players)",
     "User is logged in. Invited Swing player accounts exist.",
     ["1. Open the golf course details page and select date, session, and time slot.",
      "2. Tap Book Tee Time and choose Standard Booking.",
      "3. Add players via Invite Player → Swing player (add up to 3 players total).",
      "4. Change/select the promo for the host.",
      "5. Change/select the promo for each invited player (if any available).",
      "6. Enable Use Swing Credits for the host and confirm the host price is reduced.",
      "7. Select a payment method and tap Pay Now.",
      "8. On the Confirmed Booking page, note the booking code, then tap Finish.",
      "9. Verify the booking with the same booking code appears in the Activity menu."],
     "Book Tee Time sheet, swing player accounts, promo, payment",
     "Up to 3 Swing players are added, promos applied to host and players, Swing credits reduce host price, payment succeeds, and the booking code from the Confirmed Booking page matches the one in Activity.",
     "Covered (Automated)"),

    ("TC_TEE_004", "Book Tee Time", "Standard Booking — Host adds manual players and pays",
     "User is logged in.",
     ["1. Open the golf course details page and select date, session, and time slot.",
      "2. Tap Book Tee Time and choose Standard Booking.",
      "3. Add players via Invite Player → Manual (up to 3 players total).",
      "4. Fill each manual player's First Name, Last Name, Phone Number, and Email (email optional).",
      "5. Change/select the promo for the host and for each player (if any).",
      "6. Enable Use Swing Credits for the host and confirm the host price is reduced.",
      "7. Select a payment method and tap Pay Now.",
      "8. On the Confirmed Booking page, note the booking code, then tap Finish.",
      "9. Verify the booking with the same booking code appears in the Activity menu."],
     "Book Tee Time sheet, manual player data (first/last/phone/email)",
     "Manual players are added with valid details, promos and Swing credits applied, payment succeeds, and the booking code from the Confirmed Booking page matches the one in Activity.",
     "Covered (Automated)"),

    ("TC_TEE_005", "Book Tee Time", "Manual player — Email is optional",
     "User is logged in, on the Add a Player (manual) screen.",
     ["1. Open the golf course details page and select date, session, and time slot.",
      "2. Tap Book Tee Time and choose Standard Booking.",
      "3. Add a manual player and fill First Name, Last Name, and Phone Number only (leave Email empty).",
      "4. Confirm/save the player.",
      "5. Complete promo, Swing credits, payment, and Pay Now.",
      "6. Tap Finish and check the Activity menu."],
     "Book Tee Time sheet, manual player without email",
     "Manual player is added successfully without an email; booking completes and the booking code matches in the Activity menu.",
     "Covered (Automated)"),

    # ──────────────── MENU BOOK TEE TIME — GROUP BOOKING ────────────────
    ("TC_TEE_006", "Book Tee Time", "Group Booking — Host completes a group booking",
     "User is logged in and has a valid payment method.",
     ["1. Open the golf course details page and select date, session, and time slot.",
      "2. Tap Book Tee Time.",
      "3. Choose Group Booking.",
      "4. Configure the group booking (players / slots as required).",
      "5. Change/select promo where available and enable Use Swing Credits if applicable.",
      "6. Select a payment method and tap Pay Now.",
      "7. On the Confirmed Booking page, note the booking code, then tap Finish.",
      "8. Verify the booking with the same booking code appears in the Activity menu."],
     "Book Tee Time sheet, group booking config, payment",
     "Group Booking is created successfully, payment succeeds, the Confirmed Booking page shows a booking code, and the same booking code is found in the Activity menu.",
     "Covered (Automated)"),
]


def build():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Test Scenarios"
    ws.sheet_view.showGridLines = False

    # Title row
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(HEADERS))
    t = ws.cell(row=1, column=1, value="SWING iOS — Automation Test Scenarios")
    t.font = Font(bold=True, size=14, color="1F4E78")
    t.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 24

    # Header row
    hr = 2
    for c, h in enumerate(HEADERS, start=1):
        cell = ws.cell(row=hr, column=c, value=h)
        cell.fill = HEADER_FILL
        cell.font = WHITE_BOLD
        cell.alignment = CENTER
        cell.border = BORDER
    ws.row_dimensions[hr].height = 28

    # Column widths
    for i, w in enumerate(WIDTHS, start=1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

    # Data rows
    r = hr + 1
    for n, sc in enumerate(SCENARIOS, start=1):
        scid, module, title, precond, steps, dataref, expected, status = sc
        steps_text = "\n".join(steps)
        values = [n, scid, module, title, precond, steps_text, dataref, expected, status]
        for c, v in enumerate(values, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.border = BORDER
            if c in (1, 2, 3, 9):
                cell.alignment = CENTER
            else:
                cell.alignment = WRAP_TOP
            if c == 9:
                cell.font = BOLD
        r += 1

    ws.freeze_panes = "A3"
    wb.save(OUT)
    print(f"Saved: {OUT}  ({len(SCENARIOS)} scenarios)")


if __name__ == "__main__":
    build()
