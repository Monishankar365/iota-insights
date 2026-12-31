"""Make compact JPEG delivery copies of approved portraits using macOS sips.
This is format/size optimization only: no new imagery, retouching or changed crop.
Masters stay in the excluded local archive. Normal website builds do not need sips.
"""
import json
import hashlib
import shutil
import subprocess
from pathlib import Path
from strip_image_metadata import strip

ROOT = Path(__file__).resolve().parents[1]

def encode(source, destination, limit):
    info = subprocess.check_output(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(source)], text=True)
    dimensions = [int(line.split(':')[-1]) for line in info.splitlines() if 'pixelWidth:' in line or 'pixelHeight:' in line]
    command = ['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85']
    if max(dimensions) > limit:
        command += ['-Z', str(limit)]
    subprocess.run(command + [str(source), '--out', str(destination)], check=True, stdout=subprocess.DEVNULL)
    destination.write_bytes(strip(destination.read_bytes()))


def main():
    source = ROOT / 'src/data/people.json'
    records = json.loads(source.read_text())
    archive = ROOT / '.local-archive/portrait-masters'
    archive.mkdir(parents=True, exist_ok=True)
    manifest_path = archive / 'manifest.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    results = []
    for person in records:
        if not person.get('photo', '').startswith('/assets/images/'):
            continue
        current = ROOT / 'src' / person['photo'].lstrip('/')
        stored = list(archive.glob(person['id'] + '.*'))
        if current.name == person['id'] + '-web.jpg' and (person['id'] in manifest or stored):
            master = archive / manifest[person['id']] if person['id'] in manifest else stored[0]
        else:
            digest = hashlib.sha256(current.read_bytes()).hexdigest()[:12]
            master = archive / (person['id'] + '-' + digest + current.suffix)
            shutil.copy2(current, master)
        manifest[person['id']] = master.name
        profile = current.parent / (person['id'] + '-web.jpg')
        card = current.parent / (person['id'] + '-card.jpg')
        encode(master, profile, 1200)
        encode(master, card, 640)
        person['photo'] = '/assets/images/' + profile.name
        person['photo_card'] = '/assets/images/' + card.name
        if current != profile:
            current.unlink()
        results.append({'id': person['id'], 'original_bytes': master.stat().st_size,
                        'profile_bytes': profile.stat().st_size, 'card_bytes': card.stat().st_size})
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    source.write_text(json.dumps(records, indent=2, ensure_ascii=False) + '\n')
    (ROOT / 'test-results/portrait-optimization.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps({'portraits': len(results), 'original_bytes': sum(r['original_bytes'] for r in results),
                      'profile_bytes': sum(r['profile_bytes'] for r in results),
                      'card_bytes': sum(r['card_bytes'] for r in results)}, indent=2))

if __name__ == '__main__':
    main()
