import jwt
import datetime

# Простой секретный ключ для HS256
SECRET_KEY = "cULRVxdmq1pA418Vd04A9qaVoquqZ3OEcULRVxdmq1pA418Vd04A9qaVoquqZ3OEcULRVxdmq1pA418Vd04A9qaVoquqZ3OE="
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict, expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES):
    payload = data.copy()
    exp_time = datetime.datetime.utcnow() + datetime.timedelta(minutes=expires_minutes)
    payload["exp"] = exp_time

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def decode_access_token(token: str):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])

        if "login" in decoded and "sub" in decoded and "exp" in decoded:
            return decoded
        else:
            return None # Payload is wrong

    except jwt.ExpiredSignatureError:
        return None # Expired Token

    except jwt.InvalidTokenError as e:
        return None # Invalid Token - Broken Signature
