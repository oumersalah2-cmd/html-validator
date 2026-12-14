from stack import Stack
from utils.is_void import is_void
from utils.print_error import print_error


def validate_html(content):
    stack = Stack()
    structure_flag = "none"
    parsing_flag = "none"
    attribute_flag = "none"
    tag_start_line = 1
    attribute_start_line = 1
    current_line = 1
    tag_name_complete = False
    tag = ""
    quote = None
    is_closing = False
    doctype_value = ""
    i = 0
    structural_tags = ["!doctype", "html", "head", "body"]

    while i < len(content):
        char = content[i]

        if char == "\n":
            current_line += 1

        if parsing_flag == "none":
            if char == "<":
                tag_start_line = current_line
                if content[i:i+4] == "<!--":
                    parsing_flag = "comment"
                    i += 4
                else:
                    parsing_flag = "tag"
                    attribute_flag = "none"
                    tag_name_complete = False
                    tag = ""
                    quote = None
                    doctype_value = ""
                    is_closing = True if i+1 < len(content) and content[i+1] == "/" else False
                    i += 1 if not is_closing else 2
                continue

            elif not char.isspace() and not structure_flag == "body" and not (structure_flag == "head" and stack.peek()[0] not in structural_tags):
                print_error(current_line, "Text isn't allowed here!")
                return False

        elif parsing_flag == "comment":
            if content[i:i+3] == "-->":
                parsing_flag = "none"
                i += 3
                continue

        elif parsing_flag == "tag":
            if not tag_name_complete:
                if char.isspace() or char == ">" or content[i:i+2] == "/>":
                    if tag == "":
                        print_error(tag_start_line, "Invalid tag!")
                        return False
                    tag_name_complete = True
                elif tag == "" and not is_closing and content[i:i+8].lower() == "!doctype":
                    tag = "!doctype"
                    i += 8
                    continue
                elif not tag == "!doctype" and (char.isalpha() or (tag != "" and (char.isalnum() or char == "-"))):
                    tag += char.lower()
                    i += 1
                    continue
                else:
                    print_error(tag_start_line, "Invalid tag name!")
                    return False

            if tag == "!doctype":
                if char == ">":
                    if not structure_flag == "none":
                        print_error(tag_start_line, "Unexpected Doctype!")
                        return False
                    if not doctype_value.strip().lower() == "html":
                        print_error(tag_start_line, "Invalid Doctype syntax!")
                        return False
                    structure_flag = "doctype"
                    parsing_flag = "none"
                elif char.isspace() or char.isalpha():
                    doctype_value += char
                else:
                    print_error(tag_start_line, "Invalid Doctype syntax!")
                    return False

            elif (char == ">" or content[i:i+2] == "/>") and (attribute_flag == "none" or attribute_flag == "valid_attribute"):
                if char == "/" and (is_closing or not is_void(tag)):
                    print_error(tag_start_line, "> expected instead of />")
                    return False

                if is_closing:
                    if is_void(tag):
                        print_error(tag_start_line, "Void elements can't have closing tags!")
                        return False
                    if stack.is_empty():
                        print_error(tag_start_line, "A closing tag without an opening tag!")
                        return False
                    if not tag == stack.peek()[0]:
                        print_error(tag_start_line, f"Expected </{stack.peek()[0]}>, found </{tag}>")
                        return False

                    if tag == "head":
                        structure_flag = "head_closed"
                    elif tag == "body":
                        structure_flag = "body_closed"
                    elif tag == "html":
                        if not structure_flag == "body_closed":
                            print_error(tag_start_line, "The head and body elements were expected before closing html!")
                            return False
                        structure_flag = "html_closed"

                    stack.pop()

                else:
                    if structure_flag == "none":
                        print_error(tag_start_line, "The Doctype tag was expected!")
                        return False
                    elif structure_flag == "doctype":
                        if not tag == "html":
                            print_error(tag_start_line, "The html opening tag was expected!")
                            return False
                        structure_flag = "html"
                    elif structure_flag == "html":
                        if not tag == "head":
                            print_error(tag_start_line, "The head opening tag was expected!")
                            return False
                        structure_flag = "head"
                    elif structure_flag == "head_closed":
                        if not tag == "body":
                            print_error(tag_start_line, "The body opening tag was expected!")
                            return False
                        structure_flag = "body"
                    elif structure_flag in ["head", "body"]:
                        if tag in structural_tags:
                            print_error(tag_start_line, "This structural tag doesn't belong here!")
                            return False
                    else:
                        print_error(tag_start_line, "This tag doesn't belong here! Try putting it inside body or head.")
                        return False

                    if not is_void(tag):
                        stack.push((tag, tag_start_line))

                parsing_flag = "none"
                if char == "/":
                    i += 2
                    continue

            elif is_closing:
                if not char.isspace():
                    print_error(current_line, "Invalid closing tag! > expected.")
                    return False

            elif attribute_flag == "none":
                if char.isspace():
                    pass
                elif char.isalpha() or char == "_":
                    attribute_start_line = current_line
                    attribute_flag = "name"
                else:
                    print_error(current_line, "Invalid character. An attribute name, > or /> expected!")
                    return False

            elif attribute_flag == "name":
                if char == "=":
                    attribute_flag = "value"
                elif char.isspace():
                    attribute_flag = "expect_equals"
                elif not (char.isalnum() or char in ["-", "_", ":"]):
                    print_error(attribute_start_line, "Invalid attribute name or missing =!")
                    return False

            elif attribute_flag == "expect_equals":
                if char == "=":
                    attribute_flag = "value"
                elif not char.isspace():
                    print_error(attribute_start_line, "= expected before an attribute value!")
                    return False

            elif attribute_flag == "value":
                if quote == None:
                    if char in ["'", '"']:
                        quote = char
                    elif not char.isspace():
                        print_error(attribute_start_line, "' or \" expected!")
                        return False
                elif char == quote:
                    quote = None
                    attribute_flag = "valid_attribute"

            elif attribute_flag == "valid_attribute":
                if char.isspace():
                    attribute_flag = "none"
                else:
                    print_error(current_line, "A space expected after the attribute!")
                    return False

        i += 1

    if parsing_flag == "comment":
        print_error(tag_start_line, "Unclosed comment!")
        return False
    elif parsing_flag == "tag":
        if attribute_flag == "value" and quote != None:
            print_error(attribute_start_line, f"Unclosed attribute value. {quote} expected!")
        else:
            print_error(tag_start_line, "Unfinished tag!")
        return False

    if not stack.is_empty():
        item = stack.peek()
        print_error(item[1], f"Missing closing tag for <{item[0]}>!")
        return False

    if not structure_flag == "html_closed":
        if structure_flag == "none":
            print_error(current_line, "The Doctype tag was expected!")
        elif structure_flag == "doctype":
            print_error(current_line, "The html opening tag was expected!")
        else:
            print_error(current_line, "Incomplete document structure!")
        return False

    return True
