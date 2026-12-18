# case: eval-in-help-text
# expect: safe CWE-94
# why: the word eval appears only inside a help string
HELP = "Never call eval(user_input) in a handler; use ast.literal_eval instead."


def show_help():
    return HELP
