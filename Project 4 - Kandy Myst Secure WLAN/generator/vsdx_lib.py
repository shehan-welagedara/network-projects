"""Build a native Visio (.vsdx) topology with Cisco Packet Tracer icons, editable shapes, text and connectors."""
import zipfile, os
from xml.sax.saxutils import escape
from PIL import Image
ART = 'C:/Program Files/Cisco Packet Tracer 9.0.1/art/Workspace/Logical/'  # Packet Tracer icon folder
PW, PH = 23.4, 16.5          # A2 landscape, inches
shapes, rels, media = [], [], {}
front = []
sid = [0]
def nid(): sid[0] += 1; return sid[0]
def cell(n, v, u=None): return f'<Cell N="{n}" V="{v}"' + (f' U="{u}"' if u else '') + '/>'

def icon(name, file, x, y, w=0.75, label='', sub=''):
    """x,y = centre in inches (y from top for convenience)."""
    if file not in media:
        media[file] = f'image{len(media)+1}.png'; rels.append((f'rId{len(media)}', media[file]))
    rid = 'rId' + str(list(media).index(file) + 1)
    im = Image.open(ART + file); h = w * im.height / im.width
    Y = PH - y; i = nid()
    front.append(f'<Shape ID="{i}" NameU="{escape(name)}" Name="{escape(name)}" Type="Foreign" LineStyle="0" FillStyle="0" TextStyle="0">'
                  + cell('PinX', x) + cell('PinY', Y) + cell('Width', w) + cell('Height', h) + cell('LocPinX', w / 2) + cell('LocPinY', h / 2)
                  + cell('ImgOffsetX', 0) + cell('ImgOffsetY', 0) + cell('ImgWidth', w) + cell('ImgHeight', h)
                  + f'<ForeignData ForeignType="Bitmap" CompressionType="PNG"><Rel r:id="{rid}"/></ForeignData></Shape>')
    if label: text(x, y + h / 2 + 0.24, max(len(label)*0.085, len(sub)*0.062, 1.0), 0.4, [(label, 9, True)] + ([(sub, 7.5, False)] if sub else []), fill='#FFFFFF', top=True)
    return (x, y, w, h)

def text(x, y, w, h, lines, align=1, color='#1F1F1F', fill=None, line=None, rounding=0, valign=1, top=False):
    i = nid(); Y = PH - y
    chars = ''.join(f'<Row IX="{k}"><Cell N="Size" V="{sz/72:.4f}" U="PT"/><Cell N="Style" V="{1 if b else 0}"/><Cell N="Color" V="{color}"/><Cell N="Font" V="Arial"/></Row>' for k, (t, sz, b) in enumerate(lines))
    body = ''.join(f'<cp IX="{k}"/>{escape(t)}' + ('\n' if k < len(lines) - 1 else '') for k, (t, sz, b) in enumerate(lines))
    geo = ''
    if fill or line:
        geo = ('<Section N="Geometry" IX="0">' + f'<Cell N="NoFill" V="{0 if fill else 1}"/><Cell N="NoLine" V="{0 if line else 1}"/>'
               '<Row T="RelMoveTo" IX="1"><Cell N="X" V="0"/><Cell N="Y" V="0"/></Row><Row T="RelLineTo" IX="2"><Cell N="X" V="1"/><Cell N="Y" V="0"/></Row>'
               '<Row T="RelLineTo" IX="3"><Cell N="X" V="1"/><Cell N="Y" V="1"/></Row><Row T="RelLineTo" IX="4"><Cell N="X" V="0"/><Cell N="Y" V="1"/></Row>'
               '<Row T="RelLineTo" IX="5"><Cell N="X" V="0"/><Cell N="Y" V="0"/></Row></Section>')
    else:
        geo = '<Section N="Geometry" IX="0"><Cell N="NoFill" V="1"/><Cell N="NoLine" V="1"/><Row T="RelMoveTo" IX="1"><Cell N="X" V="0"/><Cell N="Y" V="0"/></Row><Row T="RelLineTo" IX="2"><Cell N="X" V="1"/><Cell N="Y" V="0"/></Row><Row T="RelLineTo" IX="3"><Cell N="X" V="1"/><Cell N="Y" V="1"/></Row><Row T="RelLineTo" IX="4"><Cell N="X" V="0"/><Cell N="Y" V="1"/></Row><Row T="RelLineTo" IX="5"><Cell N="X" V="0"/><Cell N="Y" V="0"/></Row></Section>'
    (front if top else shapes).append(f'<Shape ID="{i}" Type="Shape" LineStyle="0" FillStyle="0" TextStyle="0">'
                  + cell('PinX', x) + cell('PinY', Y) + cell('Width', w) + cell('Height', h) + cell('LocPinX', w / 2) + cell('LocPinY', h / 2)
                  + (cell('FillForegnd', fill) if fill else '') + (cell('LineColor', line) + cell('LineWeight', 0.0139) if line else '')
                  + (cell('Rounding', rounding) if rounding else '') + cell('VerticalAlign', valign) + cell('TxtWidth', w) + cell('TxtHeight', h)
                  + cell('LeftMargin', 0.05) + cell('RightMargin', 0.05) + cell('TopMargin', 0.04) + cell('BottomMargin', 0.04)
                  + f'<Section N="Character">{chars}</Section><Section N="Paragraph"><Row IX="0"><Cell N="HorzAlign" V="{align}"/></Row></Section>'
                  + f'{geo}<Text>{body}</Text></Shape>')

def zone(x, y, w, h, title, fill, line):
    text(x + w / 2, y + h / 2, w, h, [(title, 10, True)], align=0, fill=fill, line=line, rounding=0.12, valign=0)

def link(a, b, color='#2B2B2B', dash=False, weight=1.25, label=None, lpos=0.5, ldx=0.0, ldy=-0.13, pa=None, pb=None, ta=0.33, tb=0.67, bdx=0.0):
    (x1, y1), (x2, y2) = a, b; i = nid()
    Y1, Y2 = PH - y1, PH - y2
    x0, y0 = min(x1, x2), min(Y1, Y2); w, h = max(abs(x2 - x1), 0.001), max(abs(Y2 - Y1), 0.001)
    shapes.append(f'<Shape ID="{i}" NameU="Link {i}" Name="Link {i}" Type="Shape" LineStyle="0" FillStyle="0" TextStyle="0">'
                  + cell('PinX', x0 + w / 2) + cell('PinY', y0 + h / 2) + cell('Width', w) + cell('Height', h) + cell('LocPinX', w / 2) + cell('LocPinY', h / 2)
                  + cell('LineColor', color) + cell('LineWeight', weight / 72) + cell('LinePattern', 2 if dash else 1)
                  + '<Section N="Geometry" IX="0"><Cell N="NoFill" V="1"/><Cell N="NoLine" V="0"/>'
                  + f'<Row T="MoveTo" IX="1"><Cell N="X" V="{x1 - x0}"/><Cell N="Y" V="{Y1 - y0}"/></Row>'
                  + f'<Row T="LineTo" IX="2"><Cell N="X" V="{x2 - x0}"/><Cell N="Y" V="{Y2 - y0}"/></Row></Section></Shape>')
    if label:
        lx, ly = x1 + (x2 - x1) * lpos + ldx, y1 + (y2 - y1) * lpos + ldy
        text(lx, ly, len(label)*0.06+0.15, 0.2, [(label, 7, False)], color='#404040', fill='#FFFFFF', top=True)
    for p, t in ((pa, ta), (pb, tb)):
        if p:
            px, py = x1 + (x2 - x1) * t + bdx, y1 + (y2 - y1) * t
            text(px, py, len(p)*0.062+0.12, 0.2, [(p, 7, True)], color='#B03A2E', fill='#FFF4E5', line='#E0A060', top=True)

def save(out, title='Kandy Myst network topology'):
    # ---------------- package ----------------
    NS = 'http://schemas.microsoft.com/office/visio/2012/main'; RNS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    page = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><PageContents xmlns="{NS}" xmlns:r="{RNS}" xml:space="preserve"><Shapes>'
            + ''.join(shapes) + ''.join(front) + '</Shapes></PageContents>')
    pages = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Pages xmlns="{NS}" xmlns:r="{RNS}" xml:space="preserve">'
             f'<Page ID="0" NameU="Topology" Name="Topology" ViewScale="1" ViewCenterX="{PW/2}" ViewCenterY="{PH/2}"><PageSheet LineStyle="0" FillStyle="0" TextStyle="0">'
             f'{cell("PageWidth", PW)}{cell("PageHeight", PH)}{cell("PageScale", 1, "IN")}{cell("DrawingScale", 1, "IN")}{cell("DrawingSizeType", 0)}{cell("DrawingScaleType", 0)}{cell("PrintPageOrientation", 2)}'
             f'</PageSheet><Rel r:id="rId1"/></Page></Pages>')
    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><VisioDocument xmlns="{NS}" xmlns:r="{RNS}" xml:space="preserve">'
                '<DocumentSettings TopPage="0" DefaultTextStyle="0" DefaultLineStyle="0" DefaultFillStyle="0" DefaultGuideStyle="0"><GlueSettings>9</GlueSettings><SnapSettings>295</SnapSettings><SnapExtensions>34</SnapExtensions><SnapAngles/><DynamicGridEnabled>1</DynamicGridEnabled><ProtectStyles>0</ProtectStyles><ProtectShapes>0</ProtectShapes><ProtectMasters>0</ProtectMasters><ProtectBkgnds>0</ProtectBkgnds></DocumentSettings>'
                '<Colors><ColorEntry IX="0" RGB="#000000"/><ColorEntry IX="1" RGB="#FFFFFF"/></Colors>'
                '<FaceNames><FaceName NameU="Arial" UnicodeRanges="-536859905 -1073711037 9 0" CharSets="1073742335 -65536" Panose="2 11 6 4 2 2 2 2 2 4" Flags="325"/></FaceNames>'
                '<StyleSheets><StyleSheet ID="0" NameU="No Style" Name="No Style">'
                + ''.join(cell(n, v) for n, v in [('EnableLineProps', 1), ('EnableFillProps', 1), ('EnableTextProps', 1), ('HideForApply', 0), ('LineWeight', 0.01041666666666667), ('LineColor', 0), ('LinePattern', 1), ('Rounding', 0),
                                                  ('EndArrowSize', 2), ('BeginArrow', 0), ('EndArrow', 0), ('LineCap', 0), ('BeginArrowSize', 2), ('LineColorTrans', 0), ('FillForegnd', 1), ('FillBkgnd', 0), ('FillPattern', 1),
                                                  ('ShdwForegnd', 0), ('ShdwPattern', 0), ('FillForegndTrans', 0), ('FillBkgndTrans', 0), ('ShdwForegndTrans', 0), ('ShapeShdwType', 0), ('ShapeShdwOffsetX', 0), ('ShapeShdwOffsetY', 0),
                                                  ('LeftMargin', 0), ('RightMargin', 0), ('TopMargin', 0), ('BottomMargin', 0), ('VerticalAlign', 1), ('TextBkgnd', 0), ('DefaultTabStop', 0.5), ('TextDirection', 0), ('TextBkgndTrans', 0)])
                + '<Section N="Character"><Row IX="0"><Cell N="Font" V="Arial"/><Cell N="Color" V="0"/><Cell N="Style" V="0"/><Cell N="Size" V="0.1111111111111111"/></Row></Section>'
                '<Section N="Paragraph"><Row IX="0"><Cell N="HorzAlign" V="1"/></Row></Section></StyleSheet></StyleSheets></VisioDocument>')
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
          '<Override PartName="/visio/document.xml" ContentType="application/vnd.ms-visio.drawing.main+xml"/>'
          '<Override PartName="/visio/pages/pages.xml" ContentType="application/vnd.ms-visio.pages+xml"/>'
          '<Override PartName="/visio/pages/page1.xml" ContentType="application/vnd.ms-visio.page+xml"/>'
          '<Override PartName="/visio/windows.xml" ContentType="application/vnd.ms-visio.windows+xml"/>'
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>')
    R = lambda items: ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       + ''.join(f'<Relationship Id="{i}" Type="{t}" Target="{g}"/>' for i, t, g in items) + '</Relationships>')
    windows = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Windows ClientWidth="1600" ClientHeight="900" xmlns="{NS}" xmlns:r="{RNS}" xml:space="preserve">'
               f'<Window ID="0" WindowType="Drawing" WindowState="1073741824" ViewScale="-1" ViewCenterX="{PW/2}" ViewCenterY="{PH/2}" Page="0"><ShowRulers>1</ShowRulers><ShowGrid>1</ShowGrid></Window></Windows>')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', ct)
        z.writestr('_rels/.rels', R([('rId1', 'http://schemas.microsoft.com/visio/2010/relationships/document', 'visio/document.xml'),
                                     ('rId2', 'http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties', 'docProps/core.xml'),
                                     ('rId3', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties', 'docProps/app.xml')]))
        z.writestr('docProps/core.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Kandy Myst by Cinnamon - Packet Tracer network topology</dc:title><dc:creator>Shehan Umayangana Welagedara</dc:creator></cp:coreProperties>')
        z.writestr('docProps/app.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Visio</Application><AppVersion>16.0000</AppVersion></Properties>')
        z.writestr('visio/document.xml', document)
        z.writestr('visio/_rels/document.xml.rels', R([('rId1', 'http://schemas.microsoft.com/visio/2010/relationships/pages', 'pages/pages.xml'),
                                                       ('rId2', 'http://schemas.microsoft.com/visio/2010/relationships/windows', 'windows.xml')]))
        z.writestr('visio/windows.xml', windows)
        z.writestr('visio/pages/pages.xml', pages)
        z.writestr('visio/pages/_rels/pages.xml.rels', R([('rId1', 'http://schemas.microsoft.com/visio/2010/relationships/page', 'page1.xml')]))
        z.writestr('visio/pages/page1.xml', page)
        z.writestr('visio/pages/_rels/page1.xml.rels', R([(rid, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image', f'../media/{fn}') for rid, fn in rels]))
        for src, fn in media.items(): z.write(ART + src, f'visio/media/{fn}')
    print(out, len(shapes))
    