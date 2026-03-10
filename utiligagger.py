def get_file_contents(path: str):
    with open(path, "r") as file:
        contents = file.read()
        file.close()
    return contents


def set_file_contents(path: str, contents: str):
    with open(path, "w") as file:
        file.write(contents)
        file.close()
    return


class String:
    def pad_string(
        string: str, pad_length: int, pad_char: str = " ", pad_dir: str = "l"
    ) -> str:
        """Takes in a string and pads the pad_char to either the left or right until the string reaches the specified length.

        Raises an assertion error if pad_dir is not \'r\' or \'l\'."""
        assert pad_dir in ["l", "r"]
        if len(string) < pad_length:
            while not len(string) >= pad_length:
                if pad_dir == "l":
                    string = pad_char + string
                elif pad_dir == "r":
                    string = string + pad_char
        return string

    def get_string_chunks(string: str, chunk_size: int) -> list:
        """Takes in a string and chunk size, and returns the string split into a list with # elements of size chunk_size.

        Raises an assertion error if the size of the string cannot be evenly split into chunks."""
        assert (len(string) % chunk_size) == 0
        output = []
        chunkCount = int(len(string) / chunkSize)

        for i in range(chunkCount):
            output.append(string[:chunkSize])
            string = string[chunkSize:]

        return output

    def string_bulk_replace(
        input_string: str, patterns: list[tuple], reverse: bool = False
    ):
        """Takes in a string, list of patterns, and boolean.
        Loops over the list of patterns and replaces every occurence of the first item with the second.
        The function replaces the second item with the first if reverse is true."""
        output = input_string
        for p in patterns:
            if reverse:
                pr = (p[1], p[0])
                output = output.replace(*pr)
            else:
                output = output.replace(*p)
        return output

