# JSON Key Paths

List the terminal locations in a JSON document as [JSON Pointers][rfc]. Use the
output to compare the shape of two API responses, find paths in configuration
files, or pass locations to a tool that accepts JSON Pointers.

## Install

With Python 3.10 or newer, run this command from the repository directory,
preferably in a virtual environment.

```sh
python -m pip install .
```

## Usage

```sh
json-key-paths response.json
printf '%s\n' '{"users":[{"name":"Jo"}],"metadata":{}}' | json-key-paths
```

The second command prints a JSON array in document order.

```json
[
  "/users/0/name",
  "/metadata"
]
```

A terminal location holds a scalar, an empty object, or an empty array. The
pointer for a terminal root is the empty string. Array indexes start at zero,
and the pointer escapes `~` as `~0` and `/` as `~1`. Input is UTF-8. A duplicate
key or malformed JSON produces an error.

[rfc]: https://www.rfc-editor.org/rfc/rfc6901

## License

[MIT](LICENSE)
