from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader,PdfWriter
import math,json
R=Path(__file__).resolve().parents[2];D=R/'sdd/diagrams'
pdfmetrics.registerFont(TTFont('TNR','C:/Windows/Fonts/times.ttf'))
pdfmetrics.registerFont(TTFont('TNRB','C:/Windows/Fonts/timesbd.ttf'))
W,H=1190,842
classes=[
('MainWindow',['- selectedVehicleId: int64'],['+ showHistory(): void','+ confirmCompletion(): void']),
('MaintenanceService',['- repository: IMaintenanceRepository'],['+ completeService(plan, record): Result','+ validate(record): ValidationResult']),
('IMaintenanceRepository',[],['+ saveCompletion(plan, record): Result','+ listByVehicle(id): List<MaintenanceRecord>']),
('MaintenanceRepository',['- database: QSqlDatabase'],['+ saveCompletion(plan, record): Result','+ listByVehicle(id): List<MaintenanceRecord>']),
('Vehicle',['- id: int64','- model: QString','- mileageKm: int'],['+ updateMileage(value: int): Result']),
('ServicePlan',['- id: int64','- dueDate: Date [0..1]','- dueMileageKm: int [0..1]','- completed: bool'],['+ status(today, mileage): PlanStatus']),
('MaintenanceRecord',['- id: int64','- date: Date','- mileageKm: int','- costKopecks: int64'],['+ totalCost(): int64']),
('MaintenanceItem',['- workType: QString','- note: QString'],['+ description(): QString']),
('Refuel',['- date: Date','- mileageKm: int','- volumeMl: int','- costKopecks: int64'],['+ validate(): bool']),
('InsurancePolicy',['- number: QString','- validFrom: Date','- validTo: Date','- costKopecks: int64'],['+ isValid(today: Date): bool']),
('ReminderService',['- clock: IClock'],['+ evaluate(plan, mileage): PlanStatus']),
('IClock',[],['+ today(): Date'])]
positions=[(45,65),(335,65),(625,65),(915,65),(45,305),(335,305),(625,305),(915,305),(45,565),(335,565),(625,565),(915,565)]
def start(name,title):
 c=canvas.Canvas(str(D/(name+'.pdf')),pagesize=(W,H));c.setTitle(title);c.setFont('TNR',13);c.rect(20,20,W-40,H-40);c.drawCentredString(W/2,H-42,title);return c
def text(c,x,y,s,size=12,bold=False):c.setFont('TNRB' if bold else 'TNR',size);c.drawString(x,H-y,s)
def line(c,pts,dash=False,arrow=True,triangle=False):
 c.setDash(4,3) if dash else c.setDash()
 p=c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
 for x,y in pts[1:]:p.lineTo(x,H-y)
 c.drawPath(p);c.setDash()
 if arrow:
  x,y=pts[-1];a,b=pts[-2];dx=x-a;dy=y-b;l=math.hypot(dx,dy);ux,uy=dx/l,dy/l
  p=c.beginPath();p.moveTo(x,H-y);p.lineTo(x-ux*10-uy*4,H-(y-uy*10+ux*4));
  if triangle:p.lineTo(x-ux*10+uy*4,H-(y-uy*10-ux*4));p.close()
  else:p.moveTo(x,H-y);p.lineTo(x-ux*10+uy*4,H-(y-uy*10-ux*4))
  c.drawPath(p,fill=0)
def box(c,x,y,w,h,title,lines=(),component=False):
 c.rect(x,H-y-h,w,h);text(c,x+10,y+23,title,13,True)
 if component:
  c.rect(x+w-24,H-y-21,12,12);c.rect(x+w-28,H-y-15,7,4);c.rect(x+w-28,H-y-23,7,4)
 for i,s in enumerate(lines):text(c,x+10,y+45+i*18,s,12)
c=start('class-diagram','АвтоДневник — диаграмма классов')
for (name,attrs,ops),(x,y) in zip(classes,positions):
 w=230;h=180;c.rect(x,H-y-h,w,h);text(c,x+8,y+22,('«interface» ' if name in ['IClock','IMaintenanceRepository'] else '')+name,11,True)
 c.line(x,H-y-32,x+w,H-y-32)
 for j,s in enumerate(attrs):text(c,x+8,y+50+j*17,s,11)
 sep=y+40+max(len(attrs),1)*17;c.line(x,H-sep,x+w,H-sep)
 for j,s in enumerate(ops):text(c,x+8,sep+20+j*17,s,10)
line(c,[(275,120),(335,120)],True);line(c,[(565,120),(625,120)],True)
line(c,[(915,145),(855,145)],True,triangle=True)
line(c,[(160,245),(160,305)],True);line(c,[(450,245),(450,305)],True)
line(c,[(740,245),(740,305)],True)
line(c,[(275,375),(335,375)],False,False);text(c,280,365,'1     0..*',10)
line(c,[(160,485),(160,565)],False,False);text(c,168,515,'1',10);text(c,168,550,'0..*',10)
line(c,[(275,455),(300,455),(300,535),(450,535),(450,565)],False,False);text(c,305,525,'1        0..*',10)
line(c,[(160,305),(160,280),(740,280),(740,305)],False,False);text(c,455,273,'Vehicle 1 — 0..* MaintenanceRecord',10)
line(c,[(855,390),(915,390)],False,False)
p=c.beginPath();p.moveTo(855,H-390);p.lineTo(865,H-384);p.lineTo(875,H-390);p.lineTo(865,H-396);p.close();c.drawPath(p,fill=1);text(c,877,377,'1..*',10)
line(c,[(740,565),(740,540),(450,540),(450,485)],True)
line(c,[(855,650),(915,650)],True)
text(c,45,780,'Предел даты или пробега обязателен. Статус открытого плана вычисляется; завершение сохраняется транзакционно.',12)
c.save()
c=start('component-diagram','АвтоДневник — диаграмма компонентов')
box(c,425,80,330,90,'UI / Qt Widgets',['Формы автомобилей, ТО, заправок, полисов'],True)
box(c,425,270,330,100,'Application Services',['Сценарии, проверки, расчёт расходов'],True)
box(c,45,270,280,100,'Domain',['Сущности и правила сроков'],True)
box(c,865,270,280,100,'PDF Export',['Qt PrintSupport / IReportExporter'],True)
box(c,425,470,330,100,'SQLite Repositories',['IMaintenanceRepository и другие','Параметризованные SQL-запросы'],True)
box(c,45,470,280,100,'Clock Adapter',['IClock / локальная дата ОС'],True)
box(c,865,470,280,100,'Backup Service',['Согласованная копия и проверка'],True)
box(c,425,670,330,85,'SQLite',['Локальная база autodiary.db'],True)
for pts,label,xy in [([(590,170),(590,270)],'вызовы C++',(600,225)), ([(425,320),(325,320)],'правила',(335,307)), ([(755,320),(865,320)],'DTO отчёта',(770,307)), ([(590,370),(590,470)],'Repository API',(600,425)), ([(425,345),(365,345),(365,510),(325,510)],'IClock',(330,450)), ([(755,350),(810,350),(810,520),(865,520)],'Backup API',(770,440)), ([(590,570),(590,670)],'Qt SQL / SQLite',(600,625)), ([(1005,570),(1005,715),(755,715)],'файловые операции',(850,702))]:
 line(c,pts,True);text(c,*xy,label,11)
text(c,45,780,'Компоненты выполняются локально. Domain не зависит от GUI и SQLite; взаимодействие не требует сети.',12);c.save()
c=start('deployment-diagram','АвтоДневник — диаграмма развёртывания')
box(c,65,85,1060,640,'«device» Персональный компьютер владельца — Windows 10/11 x64')
box(c,105,145,980,280,'«executionEnvironment» Процесс АвтоДневника')
box(c,145,205,410,150,'«artifact» autodiary.exe',['UI / Application Services / Domain','Repositories / PDF Export / Backup','C++17; сборка CMake'])
box(c,665,205,370,150,'«artifact» Библиотеки Qt 6',['Core, Gui, Widgets, Sql, PrintSupport','platforms/qwindows.dll','sqldrivers/qsqlite.dll'])
line(c,[(555,280),(665,280)],True);text(c,565,266,'загрузка',11)
box(c,145,505,410,135,'Каталог данных пользователя',['«artifact» autodiary.db','QStandardPaths::AppLocalDataLocation','Таблицы истории и версия схемы'])
box(c,665,505,370,135,'Выбранный каталог файлов',['«artifact» отчёт.pdf','«artifact» резервная_копия.db','Доступ через файловую систему ОС'])
line(c,[(350,355),(350,505)],True);text(c,360,470,'SQLite: чтение / запись',11)
line(c,[(850,425),(850,505)],True);text(c,860,470,'PDF / копии',11)
text(c,105,690,'Сервер, браузер, облачная БД и подключение к Интернету для MVP не требуются.',13)
c.save()
w=PdfWriter()
for name in ['class-diagram','component-diagram','deployment-diagram']:w.append(str(D/(name+'.pdf')))
w.write(str(R/'АвтоДневник_Статические_диаграммы.pdf'))
(R/'docs/classes.json').write_text(json.dumps(classes,ensure_ascii=False),encoding='utf-8')


