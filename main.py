import os

ENTRY = (
    "Pour sizzling garlic oil, still crackling in the pan, over the "
    "steaming noodles and the bowl erupts in toasty perfume, each "
    "glossy strand tasting deep, nutty and chef-made."
)


def main():
    # The judge reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
