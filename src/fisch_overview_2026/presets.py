"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Bestiary': 'Preset Bestiary on the Fisch page.',
    'Location Marks': 'Preset Location Marks on the Fisch page.',
    'Rod Notes': 'Fisch entry called Rod Notes.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# page-zxna-476506
