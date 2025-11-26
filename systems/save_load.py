import os, json, time
BASE = os.path.dirname(os.path.abspath(__file__))
SAVES_DIR = os.path.abspath(os.path.join(BASE, '..', '..', 'saves'))

SLOTS = [1,2,3]

def slot_path(slot):
    return os.path.join(SAVES_DIR, f'slot{slot}.json')

def list_saves():
    items = []
    for s in SLOTS:
        p = slot_path(s)
        if os.path.exists(p):
            with open(p,'r',encoding='utf-8') as f:
                data = json.load(f)
            items.append({'slot': s, 'name': data.get('player',{}).get('name','Unknown'), 'created': data.get('created')})
        else:
            items.append({'slot': s, 'name': None, 'created': None})
    return items

def create_save(slot, player_name):
    data = {
        'created': time.strftime('%Y-%m-%d %H:%M:%S'),
        'player': {'name': player_name, 'hp':100, 'hunger':100, 'thirst':100},
        'inventory': ['Wood']*20 + ['Fiber']*10 + ['Metal']*5,
        'base': {'rooms':1, 'structures': []}
    }
    os.makedirs(SAVES_DIR, exist_ok=True)
    with open(slot_path(slot),'w',encoding='utf-8') as f:
        json.dump(data, f)
    return data

def load_save(slot):
    p = slot_path(slot)
    if not os.path.exists(p):
        return None
    with open(p,'r',encoding='utf-8') as f:
        return json.load(f)
