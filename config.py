# MySQL database connection configuration
mysql_config = {
    'user': 'root',
    'password': '12345678',
    'host': 'localhost',
    'database': 'Wehunt_CL'
}

# SQL Server database connection configuration
sqlserver_config = {
    'server': 'localhost',
    'database': 'OceanicJA_CL',
    'user': 'sa',
    'password': 'Amit@1234'
}

# SQL Server database connection configuration
postgres_config = {
    'server': 'localhost',
    'database': 'dragonfly',
    'user': 'root',
    'password': 'Amit@1234'
}

# platform = 'sqlserver'
# platform = 'postgres'
platform = 'MySQL'

schema = 'dbo'

# Replace with your actual file path for xlsx file of Initial data download from retool.
file_path = "/Users/amit/Documents/Work/Data Migrations/in progress/seeTrue - 2/Initial_data 77013 (WeHunt) (9).xlsx" 
# file_path = "/Users/amit/Documents/Work/Data Migrations/in progress/Omada Search (Crelate)/Initial_data 88904 (Omada Search) 3.xlsx" 

# Add all entries in a single insert statement - This is used for custom fields type and values #
tblextrafields = """
-- c james
INSERT INTO tblextrafields (columnid, accountid, entitytypeid, extrafieldname, extrafieldtype, defaultvalue) VALUES
(1,1343554,4,'Assignment Type','dropdown','Permanent Succees,Permanent Retained,RPO,Advisory / Consulting Assignment,Market Mapping'),
-- (2,1343554,4,'Deal','deals',null),
(1,1343554,11,'Fee %','number',null),
(3,1343554,4,'Fee Type','dropdown','Fee Percentage,Flat Fee'),
(4,1343554,4,'Fee %','number',null),
(5,1343554,4,'Flat Fee Amount','number',null),
(2,1343554,11,'Assignment Type','dropdown','Permanent Success,Permanent Retained,RPO,Advisory / Consulting Assignment,Market Mapping'),
(3,1343554,11,'Fee Type','dropdown','Fee Percentage,Flat Fee'),
(4,1343554,11,'Flat Fee Amount','number',null),
(6,1343554,11,'Payment Terms','dropdown','RI.BA 30 GG DFFM + 15,SDD PAGAMENTO 60,SSD PAGAMENTO 30,RI.BA 30 GG DFFM + 3,RI.BA 30 GG DFFM + 5,Fatturazione Elettronica,BONIFICO 90 GG + 15,RI.BA 120 GG DFFM,Bonifico 60 giorni data fattura,BONIFICO 30 GG DFFM. BONIFICO 90GG DFFM,Bonifico 60 gg dffm,Bonifico 90 gg dffm,Bonifico split payment 30,Bonifico split payment 60,Bonifico split payment 90,BONIFICO 30 GG DFFM,RI.BA 90GG DFFM,RID 30 GG FM,RIMESSA DIRETTA A VISTA,BONIFICO F.M. + 15,BONIFICO 30 GG DFFM +15'),
(7,1343554,11,'Target Salary','number',null),
(1,1343554,5,'Consenso Privacy Obbligatorio','checkbox',null),
(2,1343554,5,'Consenso Referenze','checkbox',null),
(6,1343554,4,'Brand','dropdown','WeHunt,WExecutive,WINclusion'),
(8,1343554,11,'N° of Tranches','dropdown','2,3'),
(1,1343554,3,'VAT','text',null),
(4,1343554,5,'Send Survey','checkbox',null),
(5,1343554,5,'Lingua','dropdown','it,en'),
(6,1343554,5,'Lingua di esportazione','dropdown','en,it'),
(7,1343554,5,'Brand','dropdown','See True,WeHunt,Wexecutive,W Advisory,W-ine'),
(8,1343554,5,'Indice','dropdown','Digital,Leadership'),
(9,1343554,5,'Target','dropdown','Junior,Middle,Senior'),
(10,1343554,5,'Professional Area','dropdown','Marketing,Operations,Finance,Sales,Human Resources'),
(2,1343554,3,'Codice Fiscale','text',null),
(3,1343554,3,'Codice SDI','text',null),
(4,1343554,3,'Email Invio Survey NPS','text',null),
(5,1343554,3,'Pec Email','text',null),
(6,1343554,3,'Email Sollecito Pagamenti','text',null),
(7,1343554,3,'Codice Agente Cliente','user',null),
(12,1343554,11,'Riferimento Contratto','date',null),
(8,1343554,3,'Payment Reminder Contact Email','text',null),
(9,1343554,3,'IBAN Cliente','text',null),
(10,1343554,3,'Enter Email sollecito pagamenti','text',null),
(1,1343554,2,'Phone 2','number',null),
(5,1343554,11,'Framework Agreement','dropdown','Yes,No'),
(11,1343554,5,'Motivazione al cambiamento','text',null),
(12,1343554,5,'AI Resume','file',null),
(11,1343554,3,'Alfa Manifatture S.p.A.','social_profile','bmcvZ0ZvVDJlSHdTNWRPUC9BOHFza2FHdW15SmpZSXg1dkttdlR5YnNPVjY2S0dMbzkvRlltM0ZuOENQNndFVg=='),
(7,1343554,4,'Organico Interno','checkbox',null),
(3,1343554,5,'Data Consenso Referenze','date',null),
(13,1343554,5,'Data Consenso Obbligatorio','date',null),
(12,1343554,3,'Accordo Quadro','checkbox',null),
(13,1343554,3,'Scadenza Accordo Quadro','date',null),
(14,105643, 5, 'Previous Owner', 'text', NULL),
-- (6,105643, 5, 'Source - Dropdown', 'dropdown', 'adzuna,android-app:,app.goto.com,bachecalavoro,bancalavoro,bing.com,byfo4.r.ag.d.sendibm3.com,careerjet,chatgpt-jobs.com,deref-gmx.com,deref-mail.com,didattica.polito.it,efinancialcareers,EmailGateway,experteer,facebook,gateway.zscalertwo.net,glassdoor,google,google-jobs,idpdecathlon.oxylane.com,Indeed,ioassicuro.it,jobbydoo,jobgether.com,jobijoba,jobiri,jobisjob,jobleads,jobrapido,jobright.ai,joinrs,jooble,lavoricreativi.com,linkedin,lnkd.in,login.microsoftonline.com,mercatinoannunci,monster,mrlavoro,njobs,otys.otysapp.com,outlook.live.com,qrcode,seetrue,sso.st.com,statics.teams.cdn.office.net,talentcom,teams.microsoft.com,tiscali,trovit,urlsand.esvalabs.com,web.telegram.org,webmail.tim.it,wehunt,wexecutive,www.careerservice.polimi.it,www.gradstem.com'), 
(15,105643, 5, 'DICHIARAZIONE DI CONSENSO PER REFERENZE PROFESSIONALI DA PARTE DI PRECEDENTI DATORI DI LAVORO', 'dropdown', 'Yes,No'),
(16,105643, 5, 'DICHIARAZIONE DI CONSENSO PER REFERENZE PROFESSIONALI DA PARTE DI PRECEDENTI DATORI DI LAVORO date', 'date_time', NULL),
(17,105643, 5, 'Mandatory privacy', 'dropdown', 'Yes,No'),
(18,105643, 5, 'DATE OF PRIVACY', 'date_time', null),
(14,77013,3,'Client Groups','dropdown','ARNOLDO MONDADORI EDITORE S.p.A.,Arrow Global,B. BRAUN AVITUM ITALY S.P.A.,Beta Utensili,BLUVACANZE S.P.A.,Boffi S.p.A,Bonomi Group Spa,BPER Banca,Canadian Solar Construction S.r.l.,CASSA LOMBARDA SPA,Coes srl,Coesia S.p.A.,Cold Chain Capital Holding Europe Spa,Colombini S.p.A,Cotonificio Albini S.p.A.,Custom S.p.A.,DANA ITALIA SRL,Dexelance S.p.A.,EDENRED ITALIA S.R.L.,EXE SRL,Farmfront Spa,Feralpi Holding S.p.A.,Fincantieri NexTech,Fincantieri spa,FLOS SPA,FUTURA CONVERTING SRL,G.I.V.A. S.p.A.,Gabrielli S.p.A.,GESA SRL,GIBBI S.R.L.,GRENKE LOCAZIONE SRL,Gruppo Desa,Gruppo Grigolin,Gruppo Herambiente Spa,GRUPPO MANIFATTURE ITALIANE SPA,Gruppo Società Gas Rimini S.p.A.,I.L.P.A. spa,I.r.c.a. Spa,Iccrea Banca S.p.A,Indel B Spa,INTERCONTINENTAL HOTELS ITALIA S.R.L,ITALIAN WINE BRANDS (iwb),Kering,LACTALIS ITALIA S.P.A.,Lodestar Spa,Lucchini RS S.p.A.,LVMH,Maggioli Spa,Marcegaglia Carbon Steel S.p.A.,Marriott International INC,MOLTENI&C S.P.A,Moons Srl,MTWH,Omet S.r.l.,OTB SpA,PELLETTERIA RICHEMONT FIRENZE S.R.L,PHARMANUTRA S.P.A.,Pinco Pallino,Reply Spa,RICHEMONT ITALIA SPA,Ricoh Italia,Riri,SABAF S.P.A.,SAG TUBI SPA,SMILE2IMPRESS S.R.L.,Sogimi Group,STC POWER S.R.L.,STERIS S.P.A.,STM S.p.A.,Sys-Dat Group,Tecfluid srl,The Brand Company S.p.A.,TOTO COSTRUZIONI GENERALI SPA,VANDEMOORTELE BAKERY PRODUCTS ITALIA S.P.A.,VIVIANA,VOILAP S.P.A.,VSG Dover Italia,Wabtec Corporation,Zucchetti Spa');
;
"""