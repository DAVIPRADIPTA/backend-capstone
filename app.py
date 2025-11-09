from flask import Flask, jsonify
from config.database import init_db, db
from routes.auth_routes import auth_bp

app = Flask(__name__)

# Inisialisasi database
init_db(app)

# Registrasi route
app.register_blueprint(auth_bp, url_prefix='/api/auth')

# Route dasar
@app.route('/')
def home():
    return jsonify({"message": "API Anemia Flask aktif 🚀"})

# Jalankan server
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
