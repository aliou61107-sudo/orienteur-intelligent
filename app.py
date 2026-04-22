from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

import sqlite3

def init_db():
    conn = sqlite3.connect('orienteur.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommandations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            interet TEXT,
            maths TEXT,
            travail TEXT,
            ambition TEXT,
            filiere TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def accueil():
    return render_template('index.html')

@app.route('/resultat', methods=['POST'])
def resultat():
    interet = request.form['interet']
    maths = request.form['maths']
    travail = request.form['travail']
    ambition = request.form['ambition']

    filiere, raison = recommander(interet, maths, travail, ambition)
    return render_template('resultat.html', filiere=filiere, raison=raison)

from datetime import datetime

@app.route('/api/recommandation', methods=['POST'])
def api_recommandation():
    interet = request.form.get('interet', '')
    maths = request.form.get('maths', '')
    travail = request.form.get('travail', '')
    ambition = request.form.get('ambition', '')

    filiere, raison = recommander(interet, maths, travail, ambition)

    # Sauvegarder dans la base de données
    conn = sqlite3.connect('orienteur.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO recommandations (date, interet, maths, travail, ambition, filiere)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (datetime.now().strftime('%Y-%m-%d %H:%M'), interet, maths, travail, ambition, filiere))
    conn.commit()
    conn.close()

    return jsonify({"filiere": filiere, "raison": raison})

def recommander(interet, maths, travail, ambition):
    if interet == 'tech' and maths == 'fort' and travail == 'seul':
        return "Informatique / Génie Logiciel", "Tu es fait pour coder — analytique, autonome et passionné de tech !"
    elif interet == 'tech' and ambition == 'startup':
        return "Informatique / Entrepreneuriat Tech", "Tu veux créer ta startup tech — fonce en informatique !"
    elif interet == 'tech' and travail == 'equipe':
        return "Réseaux et Télécommunications", "Tu aimes la tech et le travail en équipe — les réseaux sont pour toi !"
    elif interet == 'gestion' and maths == 'fort' and ambition == 'entreprise':
        return "Finance et Comptabilité", "Tu as le profil parfait pour la finance en grande entreprise !"
    elif interet == 'gestion' and travail == 'clients':
        return "Management et Commerce", "Tu aimes les gens et les affaires — le commerce est ta voie !"
    elif interet == 'art' and ambition == 'startup':
        return "Design et Multimédia", "Ta créativité combinée à ton ambition va faire de toi un entrepreneur créatif !"
    elif interet == 'art' and travail == 'clients':
        return "Communication et Marketing", "Tu es créatif et tu aimes les gens — le marketing digital est pour toi !"
    elif ambition == 'enseigner':
        return "Sciences de l'Éducation", "Tu veux aider les autres — l'enseignement est une noble voie !"
    else:
        return "Sciences Générales", "Un parcours polyvalent pour affiner ton orientation."

@app.route('/stats')
def stats():
    conn = sqlite3.connect('orienteur.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM recommandations')
    donnees = cursor.fetchall()
    conn.close()
    return jsonify(donnees)

if __name__ == '__main__':
    app.run(debug=True)