"""Build QBT Finder Actions for the Russian macOS menus of qBittorrent 5.2.3."""
from pathlib import Path
from xml.etree import ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.qtPen import QtPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainterPath, QPainterPathStroker

base=Path(__file__).resolve().parent
icondir=base.parent/'dark'/'icons'
extra={
 # Preserve the menu grid while the sidebar uses a blue folder.
 'view-categories':'M5 3.1h3.5q1.6 0 1.6 1.6v3.8q0 1.6-1.6 1.6H5q-1.7 0-1.7-1.6V4.7Q3.3 3.1 5 3.1ZM15.5 3.1H19q1.7 0 1.7 1.6v3.8q0 1.6-1.7 1.6h-3.5q-1.6 0-1.6-1.6V4.7q0-1.6 1.6-1.6ZM5 13.9h3.5q1.6 0 1.6 1.6v3.8q0 1.6-1.6 1.6H5q-1.7 0-1.7-1.6v-3.8q0-1.6 1.7-1.6ZM15.5 13.9H19q1.7 0 1.7 1.6v3.8q0 1.6-1.7 1.6h-3.5q-1.6 0-1.6-1.6v-3.8q0-1.6 1.6-1.6Z',
 # Menu glyphs use their own 24 pt outlines. The 18 pt state icons share these IDs.
 'force-recheck':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M7.8 12.2l2.9 2.9 5.9-6.2',
 'set-location':'M11 20H4.4q-2 0-2-2V6q0-2 2-2h4.2l2.6 2.8h8.3q2 0 2 2v3M2.6 10h18.7M13.5 17.5H22M18.5 14l3.5 3.5-3.5 3.5',
 'directory':'M2.5 18V6c0-1.3.8-2 2-2h4l3.1 3h7.9c1.3 0 2 .7 2 2v9c0 1.3-.7 2-2 2h-15c-1.2 0-2-.7-2-2ZM2.5 10h19',
 'edit-tracker':'M12 2.8a9.2 9.2 0 1 1 0 18.4 9.2 9.2 0 0 1 0-18.4M12 2.8C6 7 6 17 12 21.2C18 17 18 7 12 2.8M3.3 9h17.4M3.3 15h17.4',
 'export':'M5 10H3.5v9a2 2 0 0 0 2 2h13a2 2 0 0 0 2-2v-9H19M12 15V2.6M7.4 7 12 2.5 16.6 7',
 'queue':'M4 5h16M4 11h16M4 17h8M17 15l4 3-4 3Z',
 'up':'M12 20V4m-7 7 7-7 7 7',
 'down':'M12 4v16m-7-7 7 7 7-7',
 'top':'M12 21V8m-6 6 6-6 6 6M4 3h16',
 'bottom':'M12 3v13m-6-6 6 6 6-6M4 21h16',
 'clear':'M7.5 5H20q1.5 0 1.5 1.5v11Q21.5 19 20 19H7.5L2 12ZM11 9l6 6m0-6-6 6',
 'reset':'M3.5 4v6h6M4 9a8.6 8.6 0 1 1 1.5 9',
 'align':'M3 4v16M21 4v16M6 12h12m-9-3-3 3 3 3m6-6 3 3-3 3',
 'type':'M4 7V4h16v3M12 4v16m-4 0h8',
 'hash':'M10 3 6 21M18 3l-4 18M4 9h17M3 15h17',
 'magnet':'M4 10V4h5v10a3 3 0 0 0 6 0V4h5v10a8 8 0 0 1-16 0ZM4 9h5m6 0h5',
 'id':'M4 5h16q2 0 2 2v10q0 2-2 2H4q-2 0-2-2V7q0-2 2-2ZM10 10a2 2 0 1 1-4 0 2 2 0 1 1 4 0M5 16q3-4 6 0m3-6h5m-5 4h4',
 'comment':'M3 6q0-2 2-2h14q2 0 2 2v10q0 2-2 2h-8l-5 3v-3H5q-2 0-2-2ZM7 9h10M7 13h7',
 'open':'M11 5H5q-2 0-2 2v12q0 2 2 2h12q2 0 2-2v-6M14 3h7v7m0-7L10 14',
 'priority':'M5 20v-3m5 3v-7m5 7V9m5 11V4',
 'none':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M5.7 5.7l12.6 12.6',
 'normal':'M5 10h14M5 15h14',
 'high':'M5 15l7-7 7 7',
 'maximum':'M5 12l7-7 7 7M5 19l7-7 7 7',
 'order':'M9 5h12M9 12h12M9 19h12M4 5h.2M4 12h.2M4 19h.2',
 'add-peer':'M13 8a4.2 4.2 0 1 1-8.4 0 4.2 4.2 0 1 1 8.4 0M2 20q0-5 6.8-5t6.8 5m.2-10H22m-3.1-3.1v6.2',
 'add-tag':'M3 4h9l9 9-8 8-10-10ZM7 8h.1M16 5h6m-3-3v6',
 'undo':'M9 4 3 10l6 6M3 10h10q8 0 8 9',
 'redo':'M15 4l6 6-6 6m6-6h-10q-8 0-8 9',
 'cut':'M9 7a3 3 0 1 1-6 0 3 3 0 1 1 6 0M9 17a3 3 0 1 1-6 0 3 3 0 1 1 6 0M8.6 8.5 21 19M8.6 15.5 21 5',
 'paste':'M9 5H6q-2 0-2 2v12q0 2 2 2h12q2 0 2-2V7q0-2-2-2h-3M9 3h6v4H9ZM8 12h8m-8 4h6',
 'select':'M3 8V4h4m10 0h4v4m0 8v4h-4m-10 0H3v-4M7 8h10v8H7Z',
 'wildcard':'M12 4v16M5 8l14 8M5 16l14-8',
 'pattern':'M15 3v13M9.3 6.3l11.4 6.4m-11.4 0 11.4-6.4M6 18a1.2 1.2 0 1 1-2.4 0 1.2 1.2 0 1 1 2.4 0',
}
# Each entry matches the beginning of a command. Qt strips mnemonic ampersands.
# Stop before script boundaries (e.g. the Latin version in "Инфо-хеш v2").
labels=[
 ('Запустить прин','torrent-start-forced'), ('Запустить','torrent-start'),
 ('Остановить','torrent-stop'),('Удалить','list-remove'),('Переместить','set-location'),
 ('Переименовать','edit-rename'),('Править трекеры','edit-tracker'),
 ('Категория','view-categories'),('Метки','tags'),('Параметры торрента','configure'),
 ('Просмотр файла','view-preview'),('Проверить принудительно','force-recheck'),
 ('Принудительный анонс','reannounce'),('Открыть папку назначения','directory'),
 ('Очередь','queue'), ('Копировать','edit-copy'), ('Экспорт','export'),
 ('Новая','folder-new'), ('Сброс','reset'), ('Добавить','list-add'), ('Удалить все','clear'),
 ('В начало','top'), ('Вверх','up'), ('Вниз','down'), ('В конец','bottom'),
 ('Имя','type'), ('Инфо-хеш','hash'), ('Магнит-ссылку','magnet'), ('ИД торрента','id'),
 ('Комментарий','comment'), ('Путь содержимого','directory'),
 ('Открыть','open'), ('Открыть папку размещения','directory'), ('Приоритет','priority'),
 ('Подогнать столбцы','align'), ('Добавить пиров','add-peer'), ('Запретить пира','none'),
 ('Править адрес','edit-rename'), ('Повторить анонс','reannounce'),
 ('Добавить категорию','folder-new'), ('Добавить подкатегорию','folder-new'),
 ('Править категорию','edit-rename'), ('Добавить метку','add-tag'), ('Удалить пустые','clear'),
 ('Отменить действие','undo'), ('Повторить действие','redo'), ('Вырезать','cut'),
 ('Вставить','paste'), ('Выделить вс','select'), ('Скопировать адрес','insert-link'),
 ('Формат шаблона','pattern'),
]

# Menus of file priorities do not reserve an icon column. The speed and
# pattern checkboxes need to keep their own independent column as well.
inline=[
 ('Не загружать','none'), ('Обычный','normal'), ('Высокий','high'),
 ('Максимальный','maximum'), ('В показанном порядке','order'),
 ('Общая отдача','up'), ('Общая загрузка','down'),
 ('Отдача','up'), ('Загрузка','down'),
 ('Обычный текст','type'), ('Групповые символы','wildcard'), ('Регулярные выражения','pattern'),
]
def path(name):
 if name in extra:return extra[name]
 return next(ET.parse(icondir/(name+'.svg')).iter('{http://www.w3.org/2000/svg}path')).get('d')

def outline(name,unit):
 # Keep a negative bearing: a hidden QAction icon still reserves 20 pt.
 qp=QtPen(None,QPainterPath());parse_path(path(name),qp)
 stroke=QPainterPathStroker();stroke.setWidth(1.85)
 stroke.setJoinStyle(Qt.RoundJoin);stroke.setCapStyle(Qt.RoundCap)
 shape=stroke.createStroke(qp.path)
 tt=TTGlyphPen(None);pen=Cu2QuPen(tt,1.0,reverse_direction=False)
 def pt(i):
  e=shape.elementAt(i)
  return (round((e.x*.75-26)*unit/13),round((13.65-e.y*.75)*unit/13))
 i=0
 while i<shape.elementCount():
  e=shape.elementAt(i)
  if e.isMoveTo():
   if i:pen.closePath()
   pen.moveTo(pt(i))
  elif e.isLineTo():pen.lineTo(pt(i))
  else:
   pen.curveTo(pt(i),pt(i+1),pt(i+2));i+=2
  i+=1
 pen.closePath()
 return tt.glyph()

def build():
 src=TTFont(base/'Inter.ttf')
 instantiateVariableFont(src,{'opsz':14,'wght':435},inplace=True)
 cmap={k:v for k,v in src.getBestCmap().items() if 32<=k<=0x52f or 0x2000<=k<=0x206f}
 order=list(dict.fromkeys(['.notdef',*cmap.values()]))
 for g in order:
  for c in getattr(src['glyf'][g],'components',[]):
   if c.glyphName not in order:order.append(c.glyphName)
 glyphs={g:src['glyf'][g] for g in order}
 metrics={g:src['hmtx'][g] for g in order}
 unit=src['head'].unitsPerEm
 rules=['languagesystem DFLT dflt;','languagesystem cyrl dflt;','feature rlig {']
 commands=[(key,icon,0) for key,icon in labels]+[(key,icon,round(20*unit/13)) for key,icon in inline]
 # The start and priority commands have variants with a shared first word.
 commands.sort(key=lambda c:-len(c[0]))
 assert len({key for key,_,_ in commands})==len(commands)
 rules.append('@before = ['+' '.join(sorted(set(cmap.values())))+'];')
 rules.append('@start = ['+' '.join(sorted({cmap[ord(k[0])] for k,_,_ in commands}))+'];')
 rules.append("ignore sub @before @start';")
 for i,(label,icon,dx) in enumerate(commands):
  first,*rest=[cmap[ord(c)] for c in label]
  iconName='symbol'+str(i);combined='action'+str(i)
  g=outline(icon,unit);g.recalcBounds(glyphs)
  glyphs[iconName]=g;metrics[iconName]=(0,g.xMin)
  p=TTGlyphPen(glyphs)
  for n in (iconName,first):p.addComponent(n,(1,0,0,1,dx,0))
  g=p.glyph();g.recalcBounds(glyphs)
  glyphs[combined]=g;metrics[combined]=(metrics[first][0]+dx,g.xMin)
  rules.append(f"sub {first}' {' '.join(rest)} by {combined};")
 rules.append('} rlig;')
 fb=FontBuilder(unit,isTTF=True)
 fb.setupGlyphOrder(list(glyphs));fb.setupCharacterMap(cmap)
 fb.setupGlyf(glyphs);fb.setupHorizontalMetrics(metrics)
 fb.setupHorizontalHeader(ascent=1940,descent=-490,lineGap=0)
 fb.setupOS2(sTypoAscender=1940,sTypoDescender=-490,usWinAscent=1940,usWinDescent=490,sTypoLineGap=0,usWeightClass=400)
 family='QBT Finder Actions';lic=(base/'OFL.txt').read_text()
 fb.setupNameTable({'familyName':family,'styleName':'Regular','uniqueFontIdentifier':family+' 1.1','fullName':family,'psName':'QBTFinderActions-Regular','version':'Version 1.1','copyright':lic.splitlines()[0],'licenseDescription':lic,'licenseInfoURL':'https://openfontlicense.org/'})
 fb.font['head'].fontRevision=1.1
 fb.setupPost();fb.setupMaxp();addOpenTypeFeaturesFromString(fb.font,'\n'.join(rules))
 fb.save(base/'QBTFinderActions.ttf')
if __name__=='__main__':build()
