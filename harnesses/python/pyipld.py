import cbor2
from dag.codecs import dag_cbor


def roundtrip(data):
    obj = dag_cbor.decode(data)
    return dag_cbor.encode(obj)


def invalid_decode(data):
    try:
        dag_cbor.decode(data)
        return False, ""
    except Exception as err:
        return True, str(err)


def invalid_encode(data):
    obj = cbor2.loads(data)
    try:
        dag_cbor.encode(obj)
        return False, ""
    except Exception as err:
        return True, str(err)
