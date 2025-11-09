from flask import jsonify, request
from models.user import User
from config.database import db

# ==============================
# REGISTER
# ==============================
def register():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "user")

    if not (name and email and password):
        return jsonify({"error": "Lengkapi semua field"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email sudah terdaftar"}), 400

    user = User(name=name, email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "Registrasi berhasil",
        "user": user.to_dict()
    }), 201

# ==============================
# LOGIN
# ==============================
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not (email and password):
        return jsonify({"error": "Email dan password wajib diisi"}), 400

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"error": "Email tidak ditemukan"}), 404

    if user.check_password(password):
        return jsonify({
            "message": "Login berhasil",
            "user": user.to_dict()
        }), 200
    else:
        return jsonify({"error": "Password salah"}), 401
