#!/usr/bin/env python3
"""AICON Maker icon sets v2 — refined geometry, duotone accent layer,
real SVG rendering (cairosvg), plus JSON configs per project schema.
System v2: 24 grid, 20 live area, stroke 1.75, round cap/join,
radius 2/1, gap >= 2, currentColor; accent fill = currentColor @ 14%.
Each icon: (name, zh, prims, accent_prims, inspiration_en)
Primitives: line, poly(pts,closed), rect(x,y,w,h,r), circle, arc,
earc, ellipse, dot, bez([p0,c1,c2,p1,...]) cubic chain.
"""
import json, math, os, sys
try:
    import cairosvg
except ImportError:
    cairosvg = None  # SVG/JSON still build; PNG sheets need: pip install cairosvg

OUT = os.environ.get("AICON_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "icon-sets"))
STROKE = 1.75

def star(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2)))
    return ('poly', pts, True)

def spark(cx, cy, r):
    k = r * 0.2
    return ('poly', [(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
                     (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], True)

def gear(cx=12, cy=12):
    pts = []
    for i in range(8):
        a = i * 45
        for da, r in [(-15, 6.1), (-8.5, 6.1), (-8.5, 8.8), (8.5, 8.8), (8.5, 6.1), (15, 6.1)]:
            t = math.radians(a + da)
            pts.append((round(cx + r * math.cos(t), 2), round(cy + r * math.sin(t), 2)))
    return [('poly', pts, True), ('circle', cx, cy, 2.7)]

def heart_pts(cx=12, cy=12.4, s=0.53):
    pts = []
    for i in range(41):
        t = i / 40 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((round(cx + x * s, 2), round(cy - y * s, 2)))
    return pts

def shield_prims():
    right = [(19, 11)] + [(round(19 - 7 * (i / 8) ** 2, 2), round(11 + 10 * i / 8, 2))
                           for i in range(1, 9)]
    left = [(24 - x, y) for x, y in reversed(right[:-1])]
    return [('poly', [(12, 3), (19, 5.5)] + right + left + [(5, 5.5)], True),
            ('poly', [(8.8, 11.8), (11.2, 14.2), (15.4, 9.2)], False)]

def pin_prims():
    pts = []
    for i in range(25):
        a = math.radians(130 + i * (280 / 24))
        pts.append((round(12 + 6.5 * math.cos(a), 2), round(10 + 6.5 * math.sin(a), 2)))
    return [('poly', [(12, 21.5)] + pts, True), ('dot', 12, 10, 2.0)]

def dna_prims():
    a, b = [], []
    for i in range(25):
        t = i / 24
        y = 3.5 + t * 17
        x = 4.2 * math.sin(t * math.pi * 2)
        a.append((round(12 + x, 2), round(y, 2)))
        b.append((round(12 - x, 2), round(y, 2)))
    rungs = []
    for t in (0.25, 0.5, 0.75):
        y = 3.5 + t * 17
        x = 4.2 * math.sin(t * math.pi * 2)
        rungs.append(('line', round(12 - x, 2), round(y, 2), round(12 + x, 2), round(y, 2)))
    return [('poly', a, False), ('poly', b, False)] + rungs

# accent shorthand
def AC(*prims): return list(prims)

SETS = {}
COLORS = {
    "spatial": "#E4572E", "ai-agent": "#6C5CE7", "commerce": "#0E9594",
    "core-ui": "#2B2D42", "medical": "#E63946", "fitness": "#F4841A",
    "design": "#C2187A",
}

SETS["spatial"] = ("空间交互 Spatial", [
 ("floor-plan","平面图",
  [('rect',3,3,18,18,2),('line',13,3.9,13,13),('line',13,13,20.1,13),
   ('line',13,17,13,20.1),('line',9.5,17,13,17),('arc',13,17,3.5,-90,-180)],
  AC(('rect',13,3,8,10,0)),
  "Square floor plan outline with two interior walls and a door swing arc in the lower room."),
 ("cube-3d","三维体块",
  [('poly',[(12,3),(20,7.5),(20,16.5),(12,21),(4,16.5),(4,7.5)],True),
   ('poly',[(4,7.5),(12,12),(20,7.5)],False),('line',12,12,12,21)],
  AC(('poly',[(12,3),(20,7.5),(12,12),(4,7.5)],True)),
  "Isometric cube with a highlighted top face and clean Y-shaped inner edges."),
 ("layers","图层",
  [('poly',[(12,3),(21,8),(12,13),(3,8)],True),
   ('poly',[(3,12),(12,17),(21,12)],False),('poly',[(3,16),(12,21),(21,16)],False)],
  AC(('poly',[(12,3),(21,8),(12,13),(3,8)],True)),
  "Three stacked diamond layers, the top sheet solid, two chevron sheets below."),
 ("threshold","门槛/入口",
  [('poly',[(6.5,20.5),(6.5,3.5),(17.5,3.5),(17.5,20.5)],False),
   ('line',3,20.5,21,20.5),('dot',14.8,12,1.1)],
  AC(('rect',6.5,3.5,11,17,0)),
  "Tall doorway frame on a ground line with one round door knob."),
 ("stairs","楼梯",
  [('poly',[(3,20),(8,20),(8,15),(13,15),(13,10),(18,10),(18,5),(21,5),(21,20)],True),
  ],
  AC(('poly',[(3,20),(8,20),(8,15),(13,15),(13,10),(18,10),(18,5),(21,5),(21,20)],True)),
  "Architectural stair section silhouette with a diagonal handrail line above the steps."),
 ("window-light","窗/采光",
  [('rect',5,3,14,18,2),('line',12,4.2,12,19.8),('line',6.2,12,17.8,12)],
  AC(('rect',5,3,7,9,0)),
  "Four-pane window with one pane softly lit."),
 ("ruler","尺度",
  [('poly',[(3.8,18.6),(18.6,3.8),(21.4,6.6),(6.6,21.4)],True),
   ('line',8.2,15.4,9.6,16.8),('line',11.2,12.4,12.6,13.8),('line',14.2,9.4,15.6,10.8)],
  AC(('poly',[(3.8,18.6),(18.6,3.8),(21.4,6.6),(6.6,21.4)],True)),
  "Diagonal ruler with three short measurement ticks along one edge."),
 ("compass","方位",
  [('circle',12,12,9),('poly',[(15.8,8.2),(13.2,13.2),(8.2,15.8),(10.8,10.8)],True),
   ('dot',12,12,1.0)],
  AC(('poly',[(15.8,8.2),(13.2,13.2),(10.8,10.8)],True)),
  "Compass ring with a two-tone diamond needle pointing upper right."),
 ("route","动线",
  [('circle',6,18,2.8),('circle',18,6,2.8),('dot',6,18,1.0),('dot',18,6,1.0),
   ('bez',[(8.4,16.2),(12,14.5),(10,11),(15.4,7.8)])],
  AC(('circle',18,6,2.8)),
  "Two ring waypoints joined by one smooth S-curve route."),
 ("point-cloud","点云扫描",
  [('poly',[(8,3),(3,3),(3,8)],False),('poly',[(16,3),(21,3),(21,8)],False),
   ('poly',[(21,16),(21,21),(16,21)],False),('poly',[(8,21),(3,21),(3,16)],False)] +
  [('dot',x,y,1.0) for y in (8.5,12,15.5) for x in (8.5,12,15.5)],
  AC(('rect',7,7,10,10,2)),
  "Four scan corner brackets framing a neat three-by-three point cloud grid."),
 ("axes-3d","三维坐标",
  [('line',12,13,12,4.5),('line',12,13,4.5,19),('line',12,13,19.5,19),
   ('poly',[(9.3,7.2),(12,4.3),(14.7,7.2)],False),
   ('poly',[(7.6,15.9),(4.3,19.2),(8,19.6)],False),
   ('poly',[(16.4,15.9),(19.7,19.2),(16,19.6)],False),('dot',12,13,1.3)],
  AC(('circle',12,13,3.4)),
  "Three-axis 3D gizmo with arrowheads radiating from one origin point."),
 ("panorama-360","全景空间",
  [('circle',12,12,9),('ellipse',12,12,9,3.6,0),('ellipse',12,12,3.6,9,0)],
  AC(('ellipse',12,12,3.6,9,0)),
  "Sphere wireframe with one horizontal and one vertical meridian ellipse."),
])

SETS["ai-agent"] = ("AI Agent / 开发", [
 ("bot","智能体",
  [('rect',5,8,14,11,3),('line',12,8,12,4.8),('dot',12,3.6,1.1),
   ('line',5,12.5,3.2,12.5),('line',18.8,12.5,21,12.5),
   ('dot',9.5,13,1.15),('dot',14.5,13,1.15),('line',10,16.3,14,16.3)],
  AC(('rect',5,8,14,11,3)),
  "Friendly rounded robot head with antenna, ear caps, dot eyes and a straight mouth."),
 ("sparkles","生成",
  [spark(11,13,8), spark(18.5,5.5,3)],
  AC(spark(11,13,8)),
  "Large four-point generation sparkle with one small sparkle at upper right."),
 ("terminal","终端",
  [('rect',3,5,18,14,2),('poly',[(7,9.5),(10,12),(7,14.5)],False),('line',13,14.5,17,14.5)],
  AC(('rect',3,5,18,14,2)),
  "Terminal window with a chevron prompt and one command line."),
 ("code","代码",
  [('poly',[(8,7),(4,12),(8,17)],False),('poly',[(16,7),(20,12),(16,17)],False),
   ('line',13.5,5,10.5,19)],
  AC(('circle',12,12,5.5)),
  "Angle brackets with a diagonal slash between them."),
 ("workflow","工作流",
  [('rect',3,3.5,9,7,1.5),('rect',12,13.5,9,7,1.5),
   ('poly',[(12,7),(16.5,7),(16.5,13.5)],False),
   ('poly',[(14.3,11.3),(16.5,13.5),(18.7,11.3)],False)],
  AC(('rect',3,3.5,9,7,1.5)),
  "Two rounded workflow nodes connected by one smooth curved arrow."),
 ("database","数据",
  [('ellipse',12,6,8,3,0),('line',4,6,4,18),('line',20,6,20,18),
   ('earc',12,18,8,3,0,180),('earc',12,12,8,3,0,180)],
  AC(('ellipse',12,6,8,3,0)),
  "Cylinder database with elliptical top and two curved layer lines."),
 ("chip","算力",
  [('rect',7,7,10,10,2),('rect',10.4,10.4,3.2,3.2,0.8)] +
  [('line',x,7,x,4.2) for x in (9.5,12,14.5)] +
  [('line',x,16.8,x,19.8) for x in (9.5,12,14.5)] +
  [('line',7,y,4.2,y) for y in (9.5,12,14.5)] +
  [('line',16.8,y,19.8,y) for y in (9.5,12,14.5)],
  AC(('rect',7,7,10,10,2)),
  "Square processor chip with a small inner core and three pins on each side."),
 ("shield-check","权限/安全",
  shield_prims(),
  AC(('poly',[(12,3),(19,5.5),(19,11),(12,21),(5,11),(5,5.5)],True)),
  "Shield outline with a clear check mark inside."),
 ("message","对话",
  [('rect',4,5,16,12,3),('dot',8.5,11,1.1),('dot',12,11,1.1),('dot',15.5,11,1.1),
   ('poly',[(9,17),(9,20.5),(13.5,17)],False)],
  AC(('rect',4,5,16,12,3)),
  "Rounded speech bubble with three dots and a small tail."),
 ("wand","一键生成",
  [('line',4.5,19.5,14,10), spark(17,6.5,4.5), ('dot',8,5,1.0),('dot',20,13,1.0)],
  AC(spark(17,6.5,4.5)),
  "Magic wand diagonal with a four-point sparkle at its tip."),
 ("git-branch","分支",
  [('circle',7,5.5,2.5),('circle',7,18.5,2.5),('circle',17,7,2.5),
   ('line',7,8,7,16),('bez',[(17,9.5),(17,14),(9.5,13.5),(8.6,16.4)])],
  AC(('circle',17,7,2.5)),
  "Version branch diagram with three ring nodes and one curved merge line."),
 ("voice","语音",
  [('rect',9.5,3,5,11,2.5),('arc',12,11,6.5,0,180),
   ('line',12,17.5,12,20.5),('line',8,20.5,16,20.5)],
  AC(('rect',9.5,3,5,11,2.5)),
  "Capsule microphone in a U-shaped cradle on a short stand."),
])

SETS["commerce"] = ("商业运营 Commerce", [
 ("storefront","门店",
  [('poly',[(4,9),(6,4),(18,4),(20,9)],False),
   ('arc',6,9,2,0,180),('arc',10,9,2,0,180),('arc',14,9,2,0,180),('arc',18,9,2,0,180),
   ('line',6,11,6,20),('line',18,11,18,20),('line',4,20,20,20),('rect',10,14,4,6,0.8)],
  AC(('poly',[(4,9),(6,4),(18,4),(20,9)],True)),
  "Shopfront with a scalloped awning, two walls and a centered door."),
 ("coffee","咖啡餐饮",
  [('poly',[(5.5,9),(18.5,9),(17,20),(7,20)],True),('line',4,9,20,9),
   ('line',6.3,14,17.7,14),
   ('bez',[(9,6.8),(7.8,5.4),(10.2,4.8),(9,3.2)]),('bez',[(15,6.8),(13.8,5.4),(16.2,4.8),(15,3.2)])],
  AC(('poly',[(5.5,9),(18.5,9),(17.7,14),(6.3,14)],True)),
  "Takeaway coffee cup with lid, sleeve line and two wavy steam curls."),
 ("bag","零售",
  [('poly',[(6,8),(18,8),(19,20),(5,20)],True),('arc',12,8,3.5,180,360)],
  AC(('poly',[(6,8),(18,8),(19,20),(5,20)],True)),
  "Shopping bag with a semicircular handle."),
 ("chart","经营数据",
  [('poly',[(4,4),(4,20),(20,20)],False),
   ('rect',6.8,12,3.2,8,0.8),('rect',11.3,7.5,3.2,12.5,0.8),('rect',15.8,14,3.2,6,0.8)],
  AC(('rect',11.3,7.5,3.2,12.5,0.8)),
  "Bar chart with three columns, the tallest highlighted, on L-shaped axes."),
 ("receipt","订单/小票",
  [('poly',[(6,3),(18,3),(18,20),(15,18),(12,20),(9,18),(6,20)],True),
   ('line',9,8,15,8),('line',9,12,15,12)],
  AC(('poly',[(6,3),(18,3),(18,20),(15,18),(12,20),(9,18),(6,20)],True)),
  "Receipt with zigzag bottom edge and two text lines."),
 ("tag","价格/促销",
  [('poly',[(4,4),(12,4),(20,12),(12,20),(4,12)],True),('circle',8.2,8.2,1.6)],
  AC(('poly',[(4,4),(12,4),(20,12),(12,20),(4,12)],True)),
  "Diagonal price tag with a punched hole near the corner."),
 ("footfall","客流",
  [('circle',8.5,8,3.6),('arc',8.5,20.5,6,180,360),
   ('circle',16.8,9.2,2.9),('arc',16.8,20.5,4.4,185,355)],
  AC(('circle',8.5,8,3.6)),
  "Two people, front figure larger, representing visitor footfall."),
 ("clock","营业时间",
  [('circle',12,12,9),('poly',[(12,7),(12,12),(16,14.2)],False)],
  AC(('circle',12,12,9)),
  "Clock face with hour and minute hands."),
 ("card","支付",
  [('rect',3,6,18,13,2),('line',4.2,10,19.8,10),('line',6.5,15.5,10.5,15.5)],
  AC(('rect',3,6,18,4,0)),
  "Payment card with a top stripe and one short number line."),
 ("megaphone","推广",
  [('poly',[(4,10),(15,5),(15,19),(4,14)],True),
   ('line',7.5,14.5,9,20),('line',9,20,12,20),('arc',16.2,12,3.4,-50,50)],
  AC(('poly',[(4,10),(15,5),(15,19),(4,14)],True)),
  "Megaphone cone with handle and one sound arc."),
 ("star","评分",
  [star(12,12.3,9,3.7)],
  AC(star(12,12.3,9,3.7)),
  "Five-point rating star."),
 ("site-pin","选址",
  pin_prims(),
  AC(('circle',12,10,6.5)),
  "Map location pin with a solid center dot."),
])

SETS["core-ui"] = ("通用界面 Core UI", [
 ("home","首页",
  [('poly',[(4,11),(12,4),(20,11)],False),
   ('poly',[(6.5,9.8),(6.5,20),(17.5,20),(17.5,9.8)],False),
   ('poly',[(10,20),(10,14.5),(14,14.5),(14,20)],False)],
  AC(('poly',[(4,11),(12,4),(20,11),(17.5,9.8),(17.5,20),(6.5,20),(6.5,9.8)],True)),
  "House outline with pitched roof and centered door."),
 ("search","搜索",
  [('circle',11,11,6.5),('line',15.8,15.8,20.5,20.5)],
  AC(('circle',11,11,6.5)),
  "Magnifying glass with a diagonal handle."),
 ("settings","设置",
  gear(),
  AC(('circle',12,12,6.1)),
  "Eight-tooth gear with a center hole."),
 ("bell","通知",
  [('arc',12,11.5,6,180,360),('line',6,11.5,6,17),('line',18,11.5,18,17),
   ('line',4.5,17.5,19.5,17.5),('arc',12,17.5,2.6,0,180),('line',12,5.5,12,3.5)],
  AC(('poly',[(6,11.5),(6,17.5),(18,17.5),(18,11.5)],True),('arc',12,11.5,6,180,360)),
  "Notification bell with clapper and top stem."),
 ("user","用户",
  [('circle',12,7.6,4.6),('arc',12,21.5,7.2,180,360)],
  AC(('circle',12,7.6,4.6)),
  "Person with round head and shoulder arc."),
 ("heart","收藏",
  [('poly',heart_pts(),True)],
  AC(('poly',heart_pts(),True)),
  "Classic heart outline."),
 ("calendar","日程",
  [('rect',4,5,16,16,2),('line',5.2,10,18.8,10),('line',8,3,8,7),('line',16,3,16,7)] +
  [('dot',x,y,1.0) for y in (14,17.5) for x in (8,12,16)],
  AC(('rect',4,5,16,5,0)),
  "Calendar page with header band, two hangers and date dots."),
 ("folder","文件",
  [('poly',[(3,7),(9,7),(11,10),(21,10),(21,19),(3,19)],True)],
  AC(('poly',[(3,7),(9,7),(11,10),(21,10),(21,19),(3,19)],True)),
  "Folder with a raised tab on the left."),
 ("download","下载",
  [('line',12,3.5,12,14.5),('poly',[(7,10),(12,15),(17,10)],False),
   ('poly',[(5,17),(5,20),(19,20),(19,17)],False)],
  AC(('circle',12,10,6)),
  "Down arrow into an open tray."),
 ("share","分享",
  [('circle',6,12,2.6),('circle',17,5.5,2.6),('circle',17,18.5,2.6),
   ('line',8.3,10.8,14.7,6.7),('line',8.3,13.2,14.7,17.3)],
  AC(('circle',6,12,2.6)),
  "Three share nodes connected by two lines."),
 ("check-circle","完成",
  [('circle',12,12,9),('poly',[(8,12.6),(11,15.6),(16,9.2)],False)],
  AC(('circle',12,12,9)),
  "Check mark inside a circle."),
 ("edit","编辑",
  [('poly',[(5,19),(6,14.5),(16.5,4),(20,7.5),(9.5,18)],True),
   ('line',6,14.5,9.5,18),('line',14.2,6.3,17.7,9.8)],
  AC(('poly',[(6,14.5),(16.5,4),(20,7.5),(9.5,18)],True)),
  "Diagonal pencil with tip line and cap band."),
])

SETS["medical"] = ("医疗 Medical", [
 ("medical-cross","医疗十字",
  [('rect',4,4,16,16,4),('line',12,8.5,12,15.5),('line',8.5,12,15.5,12)],
  AC(('rect',4,4,16,16,4)),
  "Bold medical cross centered in a rounded square."),
 ("stethoscope","听诊器",
  [('bez',[(6,4),(6,11),(8,15),(12,15)]),('bez',[(18,4),(18,10),(16.5,13),(14.5,14.2)]),
   ('dot',6,3.6,1.2),('dot',18,3.6,1.2),
   ('bez',[(12,15),(12,18.5),(14,20),(16.5,19.6)]),('circle',18.2,18.6,2.2)],
  AC(('circle',18.2,18.6,2.2)),
  "Stethoscope U-tube with earpieces and a round chest piece."),
 ("pulse-ecg","心电图",
  [('rect',3,6,18,12,2),('poly',[(5.5,12),(9,12),(10.8,8.5),(13.2,15.5),(15,12),(18.5,12)],False)],
  AC(('rect',3,6,18,12,2)),
  "ECG pulse trace with one sharp peak inside a monitor frame."),
 ("pill","药物",
  [('rect',4,9,16,6.5,3.25),('line',12,9.9,12,14.6)],
  AC(('rect',4,9,8,6.5,3.25)),
  "Diagonal capsule pill split by one band line, half tinted."),
 ("syringe","注射",
  [('poly',[(18.8,8.8),(12.8,14.8),(9.2,11.2),(15.2,5.2)],True),
   ('line',17,7,20,4),('line',18.2,2.4,21.6,5.8),
   ('line',11,13,5,19),('line',8,10.5,13.5,16),
   ('line',14.6,8.6,16.4,10.4),('line',12.8,10.4,14.6,12.2)],
  AC(('poly',[(18.8,8.8),(12.8,14.8),(9.2,11.2),(15.2,5.2)],True)),
  "Diagonal syringe with plunger, barrel marks and needle."),
 ("thermometer","体温",
  [('rect',10,3,4,13,2),('circle',12,17.5,3.6),('line',12,7,12,16),('dot',12,17.5,1.4),
   ('line',15.4,6,16.9,6),('line',15.4,9.5,16.9,9.5)],
  AC(('circle',12,17.5,3.6)),
  "Thermometer with round bulb and two scale ticks."),
 ("dna","基因",
  dna_prims(),
  AC(('circle',12,12,4.2)),
  "DNA double helix with three horizontal rungs."),
 ("tooth","牙科",
  [('bez',[(7,4.5),(4.8,4.5),(4.2,8),(5.4,12),(6.2,16),(7.2,20),(8.6,20),
           (9.6,20),(10.2,16.5),(12,16.5),(13.8,16.5),(14.4,20),(15.4,20),
           (16.8,20),(17.8,16),(18.6,12),(19.8,8),(19.2,4.5),(17,4.5),
           (14.8,4.5),(13.6,5.6),(12,5.6),(10.4,5.6),(9.2,4.5),(7,4.5)])],
  AC(('circle',12,10,5)),
  "Molar tooth silhouette with two roots and a soft top dip."),
 ("eye-care","眼科",
  [('bez',[(3,12),(7,6.5),(17,6.5),(21,12),(17,17.5),(7,17.5),(3,12)]),
   ('circle',12,12,3.4),('dot',12,12,1.2)],
  AC(('circle',12,12,3.4)),
  "Almond eye outline with iris ring and pupil dot."),
 ("clipboard-health","病历",
  [('rect',6,4.5,12,16.5,2),('rect',9.5,3,5,3.4,1.2),
   ('line',12,10,12,16),('line',9,13,15,13)],
  AC(('rect',6,4.5,12,16.5,2)),
  "Medical clipboard with clip on top and a cross on the page."),
 ("bandage","创可贴",
  [('poly',[(5,14.5),(14.5,5),(19,9.5),(9.5,19)],True),
   ('circle',12,12,2.6),('dot',8.6,15.4,0.8),('dot',15.4,8.6,0.8)],
  AC(('circle',12,12,2.6)),
  "Diagonal adhesive bandage with center pad and two dots."),
 ("hospital","医院",
  [('rect',5,7,14,14,1.5),('line',3,21,21,21),
   ('line',12,10.5,12,15.5),('line',9.5,13,14.5,13),
   ('poly',[(10.2,21),(10.2,17.5),(13.8,17.5),(13.8,21)],False)],
  AC(('rect',5,7,14,14,1.5)),
  "Hospital building block with a cross and flat roof line."),
])

SETS["fitness"] = ("健身 Fitness", [
 ("dumbbell","哑铃",
  [('line',7.5,12,16.5,12),('rect',4.5,7,3,10,1.2),('rect',16.5,7,3,10,1.2)],
  AC(('rect',4.5,7,3,10,1.2),('rect',16.5,7,3,10,1.2)),
  "Dumbbell with two plate blocks and outer caps on a bar."),
 ("kettlebell","壶铃",
  [('arc',12,10,5,180,360),('line',7,10,8.6,13.2),('line',17,10,15.4,13.2),
   ('circle',12,16,5.2)],
  AC(('circle',12,16,5.2)),
  "Kettlebell with arched handle over a round bell body."),
 ("flame","燃脂",
  [('bez',[(12,3),(13,6),(16.5,8.5),(16.5,13.5),(16.5,17.5),(14.5,20.5),(12,20.5),
           (9.5,20.5),(7.5,17.5),(7.5,13.5),(7.5,10.5),(9,8.5),(10.3,10.3),
           (10.6,7.5),(11,5),(12,3)])],
  AC(('bez',[(12,11.5),(14,13.5),(14.8,15),(14.2,17),(13.6,18.8),(12.8,19.5),(12,19.5),
             (11.2,19.5),(10.4,18.8),(9.8,17),(9.2,15),(10,13.5),(12,11.5)])),
  "Calorie flame with a smaller inner flame."),
 ("stopwatch","计时",
  [('circle',12,13.5,7.5),('line',12,13.5,12,9.5),('line',12,13.5,15,15.5),
   ('line',12,6,12,4),('line',9,3.5,15,3.5)],
  AC(('circle',12,13.5,7.5)),
  "Stopwatch with crown button and two hands."),
 ("trophy","成就",
  [('poly',[(7,4),(17,4),(17,9),(16.2,12.5),(13.5,14.5),(10.5,14.5),(7.8,12.5),(7,9)],True),
   ('bez',[(7,6),(4.5,6),(4,9.5),(7.6,11)]),('bez',[(17,6),(19.5,6),(20,9.5),(16.4,11)]),
   ('line',12,14.5,12,17.5),('line',8,20.5,16,20.5),('line',9.5,17.5,14.5,17.5)],
  AC(('poly',[(7,4),(17,4),(17,9),(16.2,12.5),(13.5,14.5),(10.5,14.5),(7.8,12.5),(7,9)],True)),
  "Trophy cup with two handles, stem and base."),
 ("target","目标",
  [('circle',12,12,9),('circle',12,12,5.4),('dot',12,12,1.8)],
  AC(('circle',12,12,5.4)),
  "Concentric target rings with a solid center."),
 ("heart-rate","心率",
  [('poly',heart_pts(),True),
   ('poly',[(6.5,12.5),(9.5,12.5),(11,9.8),(13,15),(14.5,12.5),(17.5,12.5)],False)],
  AC(('poly',heart_pts(),True)),
  "Heart outline with an ECG pulse line across the middle."),
 ("lotus","瑜伽",
  [('bez',[(12,5),(14.5,8.5),(14.5,13),(12,15.5),(9.5,13),(9.5,8.5),(12,5)]),
   ('bez',[(5,9.5),(8.5,10),(11,12.5),(11.4,15.8),(8,15.5),(5.5,13),(5,9.5)]),
   ('bez',[(19,9.5),(15.5,10),(13,12.5),(12.6,15.8),(16,15.5),(18.5,13),(19,9.5)]),
   ('bez',[(4,17.5),(8,20),(16,20),(20,17.5)])],
  AC(('bez',[(12,5),(14.5,8.5),(14.5,13),(12,15.5),(9.5,13),(9.5,8.5),(12,5)])),
  "Lotus flower with center petal, two side petals and a base curve."),
 ("bike","骑行",
  [('circle',6.5,16.5,3.8),('circle',17.5,16.5,3.8),
   ('poly',[(6.5,16.5),(10,9.5),(14.5,9.5),(17.5,16.5),(11,16.5),(10,9.5)],False),
   ('line',8.2,8,11,8),('line',15.5,7.5,17,9.8)],
  AC(('circle',6.5,16.5,3.8),('circle',17.5,16.5,3.8)),
  "Bicycle side view with two wheels and triangular frame."),
 ("waves-swim","游泳",
  [('bez',[(3,10),(6,7.5),(9,10),(12,10),(15,7.5),(18,10),(21,10)]),
   ('bez',[(3,15),(6,12.5),(9,15),(12,15),(15,12.5),(18,15),(21,15)]),
   ('bez',[(3,20),(6,17.5),(9,20),(12,20),(15,17.5),(18,20),(21,20)]),
   ('circle',16.5,5,2.2)],
  AC(('circle',16.5,5,2.2)),
  "Three swim wave lines with a small sun dot above."),
 ("medal","奖牌",
  [('circle',12,14.5,6),('star',12,14.5,3.2,1.35),
   ('poly',[(8.5,9.5),(6,3.5),(10,3.5),(11,8.8)],False),
   ('poly',[(15.5,9.5),(18,3.5),(14,3.5),(13,8.8)],False)],
  AC(('circle',12,14.5,6)),
  "Medal disc with star and two ribbon straps."),
 ("steps","步数",
  [('ellipse',8.5,10,3,5.2,-8),('ellipse',16,15.5,3,5.2,-8),
   ('dot',5.8,4.2,0.85),('dot',8.6,3.4,0.85),('dot',11.2,4.2,0.85),
   ('dot',13.3,9.7,0.85),('dot',16.1,8.9,0.85),('dot',18.7,9.7,0.85)],
  AC(('ellipse',8.5,10,3,5.2,-8)),
  "Two footprints, one upper left and one lower right."),
])
# medal star placeholder -> real star primitive
_m = SETS["fitness"][1][10]
SETS["fitness"][1][10] = (_m[0], _m[1],
    [p if p[0] != 'star' else star(12, 14.5, 3.2, 1.35) for p in _m[2]], _m[3], _m[4])

SETS["design"] = ("设计 Design", [
 ("pen-tool","钢笔工具",
  [('poly',[(12,3.5),(17.5,14),(12,20.5),(6.5,14)],True),('circle',12,13,2.2),
   ('line',12,15.2,12,20.5)],
  AC(('poly',[(12,3.5),(17.5,14),(12,20.5),(6.5,14)],True)),
  "Pen tool nib diamond with center hole and slit."),
 ("palette","调色板",
  [('bez',[(12,3.5),(17.5,3.5),(20.5,7.5),(20.5,12),(20.5,15),(18,16),(15.5,16),
           (13.5,16),(13.5,18.5),(11.5,20.5),(8.5,20.5),(5,17.5),(3.5,13),
           (3.5,8.5),(7,3.5),(12,3.5)]),
   ('dot',8,9,1.3),('dot',12.5,7.5,1.3),('dot',16.5,10,1.3),('dot',8.5,14.5,1.3)],
  AC(('circle',12,12,7)),
  "Artist palette blob with four paint dots."),
 ("type","字体",
  [('line',5,5.5,19,5.5),('line',12,5.5,12,19),('line',8.5,19,15.5,19)],
  AC(('rect',5,4.2,14,3.4,1)),
  "Capital T letterform with top bar and foot serif line."),
 ("layout-grid","版式网格",
  [('rect',4,4,16,16,2),('line',4.9,10,19.1,10),('line',12,10.9,12,19.1)],
  AC(('rect',4,4,16,6,0)),
  "Layout frame split into header and two columns."),
 ("crop","裁切",
  [('poly',[(7,3.5),(7,17),(20.5,17)],False),('poly',[(17,20.5),(17,7),(3.5,7)],False)],
  AC(('rect',7,7,10,10,0)),
  "Two overlapping crop corner brackets."),
 ("eyedropper","吸管",
  [('circle',17.5,6.5,3.2),('poly',[(15.2,8.8),(18.2,11.8),(10.5,18.5),(6.5,19.5),(7.5,15.5)],True),
   ('dot',6,20.6,1.0)],
  AC(('circle',17.5,6.5,3.2)),
  "Diagonal eyedropper pipette with cap band."),
 ("brush","画笔",
  [('poly',[(15,4),(20,9),(12.5,16.5),(8.5,12.5)],True),
   ('bez',[(8.5,12.5),(6,15),(4.5,18),(4,20.5),(6.5,20),(10,18.5),(12.5,16.5)])],
  AC(('poly',[(15,4),(20,9),(12.5,16.5),(8.5,12.5)],True)),
  "Paint brush handle with a curved bristle tip."),
 ("shapes","图形",
  [('circle',8,8.5,4.2),('poly',[(16.5,4.3),(20.8,12),(12.2,12)],True),
   ('rect',7.5,14.5,9,7,1.5)],
  AC(('circle',8,8.5,4.2)),
  "Circle, square and triangle basic shapes overlapping."),
 ("image","图片",
  [('rect',3.5,5,17,14,2),('circle',8.5,10,1.8),
   ('poly',[(4.5,17.5),(10,12),(13.5,15.5),(16,13),(19.5,17.5)],False)],
  AC(('rect',3.5,5,17,14,2)),
  "Picture frame with sun dot and mountain line."),
 ("cursor","选择工具",
  [('poly',[(7,3.5),(18.5,11.5),(13,12.8),(15.8,19),(12.8,20.5),(10,14.5),(7,17.5)],True)],
  AC(('poly',[(7,3.5),(18.5,11.5),(13,12.8),(15.8,19),(12.8,20.5),(10,14.5),(7,17.5)],True)),
  "Selection cursor arrow."),
 ("component","组件",
  [('rect',4,4,7,7,1.5),('rect',13,4,7,7,1.5),('rect',4,13,7,7,1.5),
   ('circle',16.5,16.5,3.5)],
  AC(('rect',4,4,7,7,1.5)),
  "Four component blocks, three squares and one circle."),
 ("swatches","色卡",
  [('rect',4.5,9,8.5,11.5,1.5),('rect',9,6,8.5,11.5,1.5),('rect',13.5,3.5,7,10,1.5)],
  AC(('rect',4.5,9,8.5,11.5,1.5)),
  "Three overlapping color swatch cards fanning upward."),
])

# ---------- SVG generation ----------
def prim_path(p):
    k = p[0]
    if k == 'line':
        return f'M{p[1]} {p[2]}L{p[3]} {p[4]}'
    if k == 'poly':
        pts = p[1]
        d = f'M{pts[0][0]} {pts[0][1]}' + ''.join(f'L{x} {y}' for x, y in pts[1:])
        return d + ('Z' if p[2] else '')
    if k == 'rect':
        _, x, y, w, h, r = p
        return (f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}'
                f'A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}'
                f'V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z')
    if k == 'circle':
        _, cx, cy, r = p
        return f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0'
    if k == 'arc':
        _, cx, cy, r, a0, a1 = p
        x0, y0 = cx + r*math.cos(math.radians(a0)), cy + r*math.sin(math.radians(a0))
        x1, y1 = cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1))
        large = 1 if abs(a1-a0) > 180 else 0
        sweep = 1 if a1 > a0 else 0
        return f'M{x0:.2f} {y0:.2f}A{r} {r} 0 {large} {sweep} {x1:.2f} {y1:.2f}'
    if k == 'earc':
        _, cx, cy, rx, ry, a0, a1 = p
        x0, y0 = cx + rx*math.cos(math.radians(a0)), cy + ry*math.sin(math.radians(a0))
        x1, y1 = cx + rx*math.cos(math.radians(a1)), cy + ry*math.sin(math.radians(a1))
        large = 1 if abs(a1-a0) > 180 else 0
        sweep = 1 if a1 > a0 else 0
        return f'M{x0:.2f} {y0:.2f}A{rx} {ry} 0 {large} {sweep} {x1:.2f} {y1:.2f}'
    if k == 'ellipse':
        _, cx, cy, rx, ry, rot = p
        return (f'M{cx-rx} {cy}a{rx} {ry} {rot} 1 0 {2*rx} 0a{rx} {ry} {rot} 1 0 {-2*rx} 0')
    if k == 'bez':
        pts = p[1]
        d = f'M{pts[0][0]} {pts[0][1]}'
        for i in range(1, len(pts) - 2, 3):
            d += (f'C{pts[i][0]} {pts[i][1]} {pts[i+1][0]} {pts[i+1][1]} '
                  f'{pts[i+2][0]} {pts[i+2][1]}')
        return d
    raise ValueError(k)

def icon_group(prims, accent, color, duotone=True):
    parts = []
    if duotone:
        for p in accent:
            if p[0] == 'dot':
                parts.append(f'<circle cx="{p[1]}" cy="{p[2]}" r="{p[3]}" fill="{color}" opacity="0.16"/>')
            else:
                parts.append(f'<path d="{prim_path(p)}" fill="{color}" opacity="0.16" stroke="none"/>')
    for p in prims:
        if p[0] == 'dot':
            parts.append(f'<circle cx="{p[1]}" cy="{p[2]}" r="{p[3]}" fill="{color}"/>')
        else:
            parts.append(f'<path d="{prim_path(p)}" fill="none" stroke="{color}" '
                         f'stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round"/>')
    return ''.join(parts)

def svg_doc(prims, accent, duotone):
    if duotone:
        body = icon_group(prims, accent, "currentColor", True)
        # accent uses currentColor with opacity: recolor fills
        body = body.replace('fill="currentColor" opacity="0.16"',
                            'fill="currentColor" fill-opacity="0.14"')
    else:
        body = icon_group(prims, [], "currentColor", False)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
            f'viewBox="0 0 24 24">{body}</svg>\n')

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')

def sheet_svg(key, title, icons, color):
    W, cell, cols = 1560, 240, 6
    rows = math.ceil(len(icons) / cols)
    H = 160 + rows * 300 + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" font-family="Noto Sans CJK SC, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#FAFAF8"/>',
           f'<rect x="60" y="52" width="14" height="44" rx="4" fill="{color}"/>',
           f'<text x="92" y="88" font-size="42" font-weight="700" fill="#171717">{esc(title)}</text>',
           f'<text x="92" y="126" font-size="23" fill="#6E6E6E">24 grid · stroke 1.75 · '
           f'duotone accent · live area 20 · currentColor</text>']
    for i, (name, zh, prims, accent, insp) in enumerate(icons):
        cx = 60 + (i % cols) * cell
        cy = 170 + (i // cols) * 300
        out.append(f'<rect x="{cx}" y="{cy}" width="210" height="210" rx="20" '
                   f'fill="#FFFFFF" stroke="#E3E3DE" stroke-width="2"/>')
        out.append(f'<g transform="translate({cx+33},{cy+33}) scale(6)">'
                   f'{icon_group(prims, accent, "#1B1B1F", True).replace(chr(34)+"#1B1B1F"+chr(34)+" opacity", chr(34)+color+chr(34)+" opacity")}</g>')
        out.append(f'<text x="{cx+4}" y="{cy+246}" font-size="25" font-weight="600" '
                   f'fill="#171717">{name}</text>')
        out.append(f'<text x="{cx+4}" y="{cy+278}" font-size="23" fill="#6E6E6E">{zh}</text>')
    out.append('</svg>')
    return ''.join(out)

def overview_svg():
    W = 1560
    H = 190 + len(SETS) * 218
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" font-family="Noto Sans CJK SC, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#FAFAF8"/>',
           '<text x="60" y="70" font-size="46" font-weight="700" fill="#171717">'
           'AICON Maker — 七套真实图标 v2</text>',
           '<text x="60" y="118" font-size="25" fill="#6E6E6E">同一系统：24 网格 · '
           '1.75 描边 · 双色调填充层 · 84 枚 SVG + 7 份 JSON 配置</text>']
    y = 170
    for key, (title, icons) in SETS.items():
        color = COLORS[key]
        out.append(f'<rect x="60" y="{y}" width="10" height="34" rx="3" fill="{color}"/>')
        out.append(f'<text x="86" y="{y+28}" font-size="30" font-weight="700" '
                   f'fill="#171717">{esc(title)}</text>')
        for i, (name, zh, prims, accent, insp) in enumerate(icons):
            g = icon_group(prims, accent, "#1B1B1F", True).replace(
                '"#1B1B1F" opacity', f'"{color}" opacity')
            out.append(f'<g transform="translate({60+i*118},{y+52}) scale(3.6)">{g}</g>')
        y += 218
    out.append('</svg>')
    return ''.join(out)

# ---------- JSON configs (project schema) ----------
def shade(hexcolor, f):
    h = hexcolor.lstrip('#')
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f >= 0:
        r, g, b = (round(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (round(c * (1 + f)) for c in (r, g, b))
    return f'#{r:02X}{g:02X}{b:02X}'

SHARED = {
    "style": "flat 3D", "perspective": "front-facing, orthographic",
    "centered": True, "scale": 0.75,
    "background": {"color": "transparent", "type": "transparent",
                   "gradient": False, "padding": "medium"},
    "dimensions": {"canvas_width": 1024, "canvas_height": 1024,
                   "icon_width_ratio": 0.75, "icon_height_ratio": 0.75},
    "lighting": {"type": "soft directional", "direction": "top-right",
                 "shadow": {"enabled": True, "type": "soft",
                            "opacity": 0.2, "angle": 45}},
    "materials": {"body": "matte molded resin", "accent": "satin molded resin",
                  "secondary": "satin molded resin bevel"},
}
TEXTURE = ("Smooth, fine-grain molded resin with a shallow bevel and a soft "
           "upper-right edge highlight.")

def json_config(key, title, icons):
    base = COLORS[key]
    items = []
    for i, (name, zh, prims, accent, insp) in enumerate(icons):
        body = shade(base, [0, 0.12, -0.08, 0.2][i % 4])
        items.append({
            "type": name, "inspiration": insp,
            "colors": {"body_main": body, "accent": shade(body, -0.18),
                       "details": {"secondary": shade(body, 0.55),
                                   "shadow_base": shade(body, -0.45)}},
            "details": {"primary_feature": True,
                        "secondary_feature": bool(accent),
                        "cord_visible": False, "texture": TEXTURE},
        })
    return {"icon_set": {"name": f"AICON {title}", "shared": SHARED, "icons": items}}

def main():
    import shutil
    for sub in ("svg-outline", "svg-duotone", "json"):
        shutil.rmtree(os.path.join(OUT, sub), ignore_errors=True)
        os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    total = 0
    for key, (title, icons) in SETS.items():
        for variant in ("svg-outline", "svg-duotone"):
            os.makedirs(os.path.join(OUT, variant, key), exist_ok=True)
        for name, zh, prims, accent, insp in icons:
            with open(os.path.join(OUT, "svg-outline", key, name + ".svg"), "w") as f:
                f.write(svg_doc(prims, accent, False))
            with open(os.path.join(OUT, "svg-duotone", key, name + ".svg"), "w") as f:
                f.write(svg_doc(prims, accent, True))
            total += 1
        with open(os.path.join(OUT, "json", key + ".json"), "w") as f:
            json.dump(json_config(key, title, icons), f, ensure_ascii=False, indent=2)
        if cairosvg:
            cairosvg.svg2png(bytestring=sheet_svg(key, title, icons, COLORS[key]).encode(),
                             write_to=os.path.join(OUT, f"sheet-{key}.png"))
        print("sheet", key)
    if cairosvg:
        cairosvg.svg2png(bytestring=overview_svg().encode(),
                         write_to=os.path.join(OUT, "overview-v2.png"))
    print("icons:", total, "sets:", len(SETS))

if __name__ == "__main__":
    main()
