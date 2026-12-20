// Use display text for the prompt, keeping identifiers stable in selection state.
export function compileScene(options) {
  const { character, vehicle, rims, clothing, location, pose, fx,
    camera, lens, angle, lighting, mood, ratio } = options;
  if (!character?.sex || !character.skinTone || !character.hairStyle) return '';
  const words = text => text.replaceAll('_', ' ');
  const scene = [
    'A ' + words(character.skinTone) + ' ' + character.sex + ' with ' + words(character.hairStyle),
    pose && 'in ' + pose.name,
    location && 'at ' + location.name,
    clothing.length && 'wearing ' + clothing.join(', '),
    vehicle && 'beside ' + vehicle.name + (rims ? ' with ' + rims.name + ' wheels' : '')
  ].filter(Boolean).join(', ');
  return [
    scene,
    'Shot on ' + words(camera) + ' using ' + lens + ', ' + words(angle) + ', ' + words(lighting),
    fx.length && 'FX: ' + fx.join(', '),
    'Mood: ' + mood,
    'Image ratio: ' + ratio
  ].filter(Boolean).join('. ');
}
