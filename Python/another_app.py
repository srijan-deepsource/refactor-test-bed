from Python.app import app, set_user_id

@app.route('/set/<uid>')
def set_uid(uid):
    set_user_id(uid)
    return f"user_id set to {uid}"
