from wordit.__main__ import main


def test_approved_reference_goes_live(capsys, tmp_path):
    # The fake operator types a sentence, approves the suggestion, then stops the program.

    keys = ["Turn with me to John 3:16", "a", ""]

    def fake_operator(prompt):
        return keys.pop(0)

    main(read_input=fake_operator, log_file=tmp_path / "decisions.log")
    shown = capsys.readouterr().out
    assert "LIVE: John 3:16 (KJV)" in shown


def test_rejected_reference_does_not_go_live(capsys, tmp_path):
    # The fake operator types a sentence, rejects the suggestion, then stops the program.
    keys = ["Turn with me to John 3:16", "r", ""]

    def fake_operator(prompt):
        return keys.pop(0)

    main(read_input=fake_operator, log_file=tmp_path / "decisions.log")
    shown = capsys.readouterr().out
    assert "LIVE:" not in shown


def test_no_references_found(capsys, tmp_path):
    # The fake operator types a sentence with no references, then stops the program.
    keys = ["Halelujah, people of God", ""]

    def fake_operator(prompt):
        return keys.pop(0)

    main(read_input=fake_operator, log_file=tmp_path / "decisions.log")
    shown = capsys.readouterr().out
    assert "No valid Bible reference found in the text." in shown


def test_invalid_reference(capsys, tmp_path):
    # The fake operator types an invalid reference, then stops the program.
    keys = ["John 4:109", ""]

    def fake_operator(prompt):
        return keys.pop(0)

    main(read_input=fake_operator, log_file=tmp_path / "decisions.log")
    shown = capsys.readouterr().out
    assert "No valid Bible reference found in the text." in shown


def test_decision_is_saved_to_the_log(tmp_path):
    # The fake operator approves John 3:16, then stops the program.
    keys = ["Turn with me to John 3:16", "a", ""]
    log_file = tmp_path / "decisions.log"

    def fake_operator(prompt):
        return keys.pop(0)

    main(read_input=fake_operator, log_file=log_file)
    assert log_file.read_text().endswith("APPROVED John 3:16\n")
