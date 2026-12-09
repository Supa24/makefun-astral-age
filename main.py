"""Astral Age Sprint entry: copies keyframes.jpg to the output entry.png."""
import os, shutil
def main():
    out = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.png')
    _out_dir = os.path.dirname(out)
    if _out_dir:
        os.makedirs(_out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keyframes.jpg'), out)
    print(out)


if __name__ == '__main__':
    main()
