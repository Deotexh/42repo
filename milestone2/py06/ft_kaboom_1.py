def test_import() -> None:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    dark_spell_record("Hollow purple", "Blue lapse and red reversal")


print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
test_import()
