import calendar

from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.graphics import shapes, renderPDF

YEAR = 2020

def full_year(start_month):
    '''"start_month" gives the 1-indexed month to start the page on'''
    mons = []
    reqd = 0
    # figure the actual days for each month
    for mon in range(12):
        weeks = calendar.monthcalendar(YEAR, mon + start_month)
        weeks[-1] = filter(None, weeks[-1])
        mdays = []
        for week in weeks:
            mdays.extend(week)
        reqd = max(reqd, len(mdays))
        mons.append(mdays)

    LEFTMARGIN = 5
    DAYCOLWIDTH = 50
    CELLWIDTH  = 92
    CELLHEIGHT = 20
    TOPROWHEIGHT = 30
    WIDTH = LEFTMARGIN + DAYCOLWIDTH + CELLWIDTH*12
    HEIGHT = reqd * CELLHEIGHT + TOPROWHEIGHT

    d = shapes.Drawing(WIDTH, HEIGHT)
    d.add(shapes.Rect(0, 0, WIDTH, HEIGHT, fillColor=colors.HexColor(0xD0D0D0)))


    # month headings
    for i in range(12):
        x = LEFTMARGIN + i*CELLWIDTH + DAYCOLWIDTH + CELLWIDTH/2
        d.add(shapes.String(x, HEIGHT-18, str(calendar.month_abbr[i + start_month]).upper(),
            fontSize=10, fontName='Helvetica-BoldOblique', textAnchor='middle'))

    # day row headings
    for i in range(reqd):
        y = HEIGHT - i*CELLHEIGHT - TOPROWHEIGHT
        d.add(shapes.String(LEFTMARGIN + 10, y-14, str(calendar.day_abbr[i%7]).upper(),
            fontSize=10, fontName='Helvetica'))

    # cells for each day, light grey background if weekend
    lightgrey = colors.HexColor(0xD0D0D0)
    for j in range(12):
        x = LEFTMARGIN + j*CELLWIDTH + DAYCOLWIDTH
        for i in range(reqd):
            if i >= len(mons[j]) or not mons[j][i]: continue
            y = HEIGHT - i*CELLHEIGHT - TOPROWHEIGHT
            color = (i%7 > 4) and lightgrey or colors.white
            d.add(shapes.Rect(x, y, CELLWIDTH, -CELLHEIGHT, fillColor=color, strokeWidth=0.5))
            d.add(shapes.String(x+1, y-7.5, str(mons[j][i]), fontName='Helvetica', fontSize=8))
    return d

def full_year_horizontal(start_month):
    '''"start_month" gives the 1-indexed month to start the page on'''
    mons = []
    reqd = 0
    for mon in range(12):
        weeks = calendar.monthcalendar(YEAR, mon + start_month)
        weeks[-1] = filter(None, weeks[-1])
        mdays = []
        for week in weeks:
            mdays.extend(week)
        reqd = max(reqd, len(mdays))
        mons.append(mdays)

    LEFTMARGIN = 5
    DAYCOLWIDTH = 50
    CELLWIDTH  = 30
    CELLHEIGHT = 20
    TOPROWHEIGHT = 30
    WIDTH = LEFTMARGIN + DAYCOLWIDTH + CELLWIDTH*37
    HEIGHT = reqd * CELLHEIGHT + TOPROWHEIGHT

    d = shapes.Drawing(WIDTH, HEIGHT)

    d.add(shapes.Rect(0, 0, WIDTH, HEIGHT, fillColor=colors.HexColor(0xD0D0D0)))

    # day row headings
    for i in range(reqd):
        x = LEFTMARGIN + i*CELLWIDTH + DAYCOLWIDTH + CELLWIDTH/10
        d.add(shapes.String(x+10, HEIGHT-18, str(calendar.day_abbr[i%7]).upper(),
            fontSize=10, fontName='Helvetica-BoldOblique', textAnchor='middle'))

    # month headings
    for i in range(12):
        y = HEIGHT - i*CELLHEIGHT*3 - TOPROWHEIGHT
        d.add(shapes.String(LEFTMARGIN + 10, y-30, str(calendar.month_abbr[i + start_month]).upper(),
            fontSize=10, fontName='Helvetica'))

    

    # cells for each day, light grey background if weekend
    lightgrey = colors.HexColor(0xD0D0D0)
    for j in range(12):
        y = HEIGHT - j*CELLHEIGHT*3 - TOPROWHEIGHT
        for i in range(reqd):
            if i >= len(mons[j]) or not mons[j][i]: continue
            x = LEFTMARGIN + i*CELLWIDTH + DAYCOLWIDTH
            color = (i%7 > 4) and lightgrey or colors.white
            d.add(shapes.Rect(x, y, CELLWIDTH, -CELLHEIGHT*3, fillColor=color, strokeWidth=0.5))
            d.add(shapes.String(x+1, y-7.5, str(mons[j][i]), fontName='Helvetica', fontSize=8))
    return d

if __name__ == '__main__':
    c = canvas.Canvas('output/vertical.pdf', pagesize=landscape(A3))
    c.linearGradient(1050, 200, 180, 100, (colors.HexColor(0x833AB4), colors.HexColor(0xFD1D1D), colors.HexColor(0xFCB045)), (0, 0.5, 1))    
    cal = full_year(1)
    renderPDF.draw(cal, c, 10, 10)
    c.setFont("Helvetica-BoldOblique", 24)
    c.drawString(500, 800, "Calendar " + str(YEAR))
    c.showPage()
    c.save()

    c = canvas.Canvas('output/horizontal.pdf', pagesize=landscape(A3))
    c.linearGradient(1050, 200, 180, 100, (colors.HexColor(0x2A7B9B), colors.HexColor(0x57C785), colors.HexColor(0xEDDD53)), (0, 0.5, 1))    
    cal = full_year_horizontal(1)
    renderPDF.draw(cal, c, 10, 10)
    c.setFont("Helvetica-BoldOblique", 24)
    c.drawString(500, 800, "Calendar " + str(YEAR))
    c.showPage()
    c.save()

    import subprocess
    subprocess.call(['open', 'output/vertical.pdf'])
    subprocess.call(['open', 'output/horizontal.pdf'])