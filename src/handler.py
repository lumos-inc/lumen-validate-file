import json

def handler(event, context):
    print('EVENT:', json.dumps(event))
    print('REQUEST ID:', context.aws_request_id)
    return {
        'ok': True
    }