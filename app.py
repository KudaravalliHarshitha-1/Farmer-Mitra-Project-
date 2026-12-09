from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'farmer-mitra-demo-secret-change-me')
DB = os.path.join(os.path.dirname(__file__), 'data', 'farmer_mitra.db')

EQUIPMENT = [
 ('Tractor','ట్రాక్టర్','🚜',700, 'Per hour'),('Rotavator','రోటావేటర్','🌱',500,'Per hour'),('Power Tiller','పవర్ టిల్లర్','⚙️',400,'Per hour'),('Harvester','హార్వెస్టర్','🌾',2500,'Per hour'),('Oil Engine / Irrigation Pump','ఆయిల్ ఇంజిన్ / నీటి పంపు','💧',300,'Per day'),('Seed Drill Machine','సీడ్ డ్రిల్ యంత్రం','🌱',600,'Per hour'),('Cultivator','కల్టివేటర్','🚜',450,'Per hour'),('Power Sprayer','పవర్ స్ప్రేయర్','💦',250,'Per day'),('Thresher','థ్రెషర్','🌾',900,'Per hour'),('Paddy Transplanter','వరి నాటే యంత్రం','🌾',1800,'Per hour'),('Water Pump','నీటి మోటారు','💧',250,'Per day'),('Mini Harvester','మినీ హార్వెస్టర్','🌾',1600,'Per hour'),('Tractor Trolley','ట్రాక్టర్ ట్రాలీ','🛻',500,'Per trip'),('Brush Cutter','బ్రష్ కట్టర్','🌿',300,'Per day'),('Fertilizer Spreader','ఎరువులు చల్లే యంత్రం','🌱',350,'Per day')]
GODOWNS = [
 ('Krishna Farmers Storage','విజయవాడ, ఆంధ్రప్రదేశ్', '500 MT','Available','₹2 / bag / day'),
 ('Rythu Seva Godown','గుడివాడ, ఆంధ్రప్రదేశ్','300 MT','Available','₹1.5 / bag / day'),
 ('Green Harvest Warehouse','మచిలీపట్నం, ఆంధ్రప్రదేశ్','750 MT','Limited','₹2 / bag / day'),
 ('Village Grain Storage','గన్నవరం, ఆంధ్రప్రదేశ్','250 MT','Available','₹1 / bag / day'),
 ('Agri Safe Storage','నూజివీడు, ఆంధ్రప్రదేశ్','400 MT','Available','₹1.75 / bag / day')]
CENTERS = [
 ('రైతు భరోసా కేంద్రం (RBK)','రైతు భరోసా కేంద్రం','విత్తనాలు, ఎరువులు, పంట సలహాలు','🏡','https://static.toiimg.com/thumb/msid-84771251%2Cwidth-1280%2Cheight-720%2Cresizemode-72/84771251.jpg'),
 ('కామన్ సర్వీస్ సెంటర్ (CSC)','గ్రామీణ కామన్ సర్వీస్ సెంటర్','ఆన్‌లైన్ దరఖాస్తులు, బిల్లుల చెల్లింపులు, ప్రభుత్వ డిజిటల్ సేవలు','🏢','https://images.bhaskarassets.com/web2images/521/2025/05/19/d9d1a5ff-ac6b-4175-9905-580d42d2aa72_1747640394644.jpg'),
 ('వ్యవసాయ సేవా కేంద్రం','రైతులకు వ్యవసాయ సేవలు','నేల పరీక్ష, నాణ్యమైన విత్తనాలు మరియు ఎరువుల సమాచారం, పంటల సలహాలు','🌾','https://upload.wikimedia.org/wikipedia/commons/b/bc/An_IFFCO_Farmer_service_centre.jpg'),
 ('డిజిటల్ సేవా కేంద్రం','గ్రామీణ డిజిటల్ సేవా కేంద్రం','ఆన్‌లైన్ ప్రభుత్వ సేవలు, డిజిటల్ దరఖాస్తులు మరియు సహాయం','💻','https://www.wifichoupal.in/assets/images/about-3.jpg')]


SCHEMES = [('PM-KISAN','అర్హులైన రైతులకు ఆదాయ మద్దతు పథకం','https://pmkisan.gov.in/'),('PM Fasal Bima Yojana','పంట బీమా సమాచారం మరియు నమోదు','https://pmfby.gov.in/'),('Soil Health Card','నేల పరీక్ష మరియు నేల ఆరోగ్య కార్డు','https://soilhealth.dac.gov.in/'),('Kisan Credit Card','వ్యవసాయ రుణ సౌకర్యం గురించి సమాచారం','https://www.myscheme.gov.in/')]

MARKET = [
 ('Vijayawada','Rice','వరి',2300,'quintal'),('Vijayawada','Maize','మొక్కజొన్న',1950,'quintal'),('Vijayawada','Wheat','గోధుమ',2150,'quintal'),('Vijayawada','Cotton','పత్తి',6200,'quintal'),('Guntur','Rice','వరి',2280,'quintal'),('Guntur','Chilli','మిరప',12500,'quintal'),('Guntur','Cotton','పత్తి',6150,'quintal'),('Machilipatnam','Rice','వరి',2250,'quintal'),('Machilipatnam','Black Gram','మినుములు',7200,'quintal'),('Gudivada','Maize','మొక్కజొన్న',1980,'quintal'),('Gudivada','Rice','వరి',2320,'quintal'),('Eluru','Paddy','ధాన్యం',2290,'quintal')]

def db():
    con=sqlite3.connect(DB); con.row_factory=sqlite3.Row; return con

def init_db():
    os.makedirs(os.path.dirname(DB),exist_ok=True)
    with db() as c:
        c.executescript("""CREATE TABLE IF NOT EXISTS farmers(id INTEGER PRIMARY KEY, name TEXT, mobile TEXT UNIQUE, village TEXT, password TEXT);
        CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY, farmer TEXT, equipment TEXT, date TEXT, hours TEXT, mobile TEXT);
        CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY, farmer TEXT, category TEXT, amount REAL, note TEXT, created TEXT);
        CREATE TABLE IF NOT EXISTS buyers(id INTEGER PRIMARY KEY, farmer TEXT, crop TEXT, quantity TEXT, price TEXT, mobile TEXT, location TEXT);
        CREATE TABLE IF NOT EXISTS sms_log(id INTEGER PRIMARY KEY, mobile TEXT, message TEXT, created TEXT);""")
        if not c.execute('SELECT id FROM farmers LIMIT 1').fetchone():
            c.execute('INSERT INTO farmers(name,mobile,village,password) VALUES(?,?,?,?)',('Demo Farmer','9999999999','Vijayawada','farmer123'))
init_db()

def login_required(): return 'farmer' in session

@app.route('/', methods=['GET','POST'])
def login():
    if request.method=='POST':
        mobile=request.form.get('mobile','').strip(); password=request.form.get('password','')
        with db() as c: f=c.execute('SELECT * FROM farmers WHERE mobile=? AND password=?',(mobile,password)).fetchone()
        if f:
            session['farmer']=f['name']; session['mobile']=f['mobile']; session['village']=f['village']; return redirect(url_for('page',slug='dashboard'))
        flash('Login details are incorrect. Demo: 9999999999 / farmer123','error')
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    name=request.form.get('name','').strip(); mobile=request.form.get('mobile','').strip(); village=request.form.get('village','').strip(); password=request.form.get('password','')
    if not all([name,mobile,village,password]): flash('Please fill all fields.','error'); return redirect(url_for('login'))
    try:
        with db() as c: c.execute('INSERT INTO farmers(name,mobile,village,password) VALUES(?,?,?,?)',(name,mobile,village,password))
        flash('Registration successful. Please login.','success')
    except sqlite3.IntegrityError: flash('This mobile number is already registered.','error')
    return redirect(url_for('login'))

@app.route('/logout')
def logout(): session.clear(); return redirect(url_for('login'))

@app.route('/<slug>', methods=['GET','POST'])
def page(slug):
    if not login_required(): return redirect(url_for('login'))
    allowed=['dashboard','weather','prices','equipment','storage','village-services','schemes','marketplace','expenses','alerts','voice','sms','comparison']
    if slug not in allowed: return redirect(url_for('page',slug='dashboard'))
    if request.method=='POST':
        with db() as c:
            if slug=='equipment':
                c.execute('INSERT INTO bookings(farmer,equipment,date,hours,mobile) VALUES(?,?,?,?,?)',(session['farmer'],request.form.get('equipment'),request.form.get('date'),request.form.get('hours'),session['mobile']))
                flash('Booking request saved. The equipment owner can contact you.','success')
            elif slug=='expenses':
                c.execute('INSERT INTO expenses(farmer,category,amount,note,created) VALUES(?,?,?,?,?)',(session['farmer'],request.form.get('category'),float(request.form.get('amount') or 0),request.form.get('note'),datetime.now().strftime('%Y-%m-%d')))
                flash('Expense saved successfully.','success')
            elif slug=='marketplace':
                c.execute('INSERT INTO buyers(farmer,crop,quantity,price,mobile,location) VALUES(?,?,?,?,?,?)',(session['farmer'],request.form.get('crop'),request.form.get('quantity'),request.form.get('price'),session['mobile'],request.form.get('location')))
                flash('Your crop listing has been published.','success')
            elif slug=='sms':
                c.execute('INSERT INTO sms_log(mobile,message,created) VALUES(?,?,?)',(request.form.get('mobile'),request.form.get('message'),datetime.now().strftime('%Y-%m-%d %H:%M')))
                flash('SMS demo message saved. Connect an SMS provider to deliver real SMS.','success')
        return redirect(url_for('page',slug=slug))
    data={}
    with db() as c:
        data['bookings']=c.execute('SELECT * FROM bookings WHERE farmer=? ORDER BY id DESC',(session['farmer'],)).fetchall()
        data['expenses']=c.execute('SELECT * FROM expenses WHERE farmer=? ORDER BY id DESC',(session['farmer'],)).fetchall()
        data['expense_total']=sum(x['amount'] for x in data['expenses'])
        data['buyers']=c.execute('SELECT * FROM buyers ORDER BY id DESC').fetchall()
        data['sms_log']=c.execute('SELECT * FROM sms_log ORDER BY id DESC').fetchall()
    data['equipment']=EQUIPMENT; data['godowns']=GODOWNS; data['centers']=CENTERS; data['schemes']=SCHEMES; data['market']=MARKET
    data['cities']=sorted(set(x[0] for x in MARKET))
    return render_template('page.html',slug=slug,data=data,farmer=session['farmer'],village=session['village'])

@app.route('/api/prices')
def api_prices():
    city=request.args.get('city','Vijayawada')
    return jsonify([{'crop':r[1],'telugu':r[2],'price':r[3],'unit':r[4]} for r in MARKET if r[0].lower()==city.lower()])

if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=True)
