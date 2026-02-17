import datetime
import zoneinfo

def get_current_date():
    return datetime.datetime.now().date().isoformat()

def get_current_time():
    return datetime.datetime.now().isoformat()

def get_timezone():
    return str(datetime.datetime.now().astimezone().tzinfo)
