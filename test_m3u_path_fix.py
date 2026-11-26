import os, tempfile, unittest
import m3u_path_fix as m


class T(unittest.TestCase):
    def test_line(self):
        self.assertEqual(m.fix_line("D:\\Music\\Rock\\a.mp3\r\n", "D:\\Music", "/sdcard/Music"), "/sdcard/Music/Rock/a.mp3\r\n")

    def test_prefix_case_insensitive(self):
        self.assertEqual(m.fix_line("d:\\music\\a.mp3\n", "D:\\Music", "/s"), "/s/a.mp3\n")

    def test_comments_untouched(self):
        s = "#EXTINF:123,Artist \\ Title\n"
        self.assertEqual(m.fix_line(s, "D:", "/s"), s)

    def test_only_prefix_replaced(self):
        self.assertEqual(m.fix_line("E:\\D:\\x.mp3\n", "D:", "/s"), "E:/D:/x.mp3\n")

    def test_folder(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "a.m3u8")
        open(p, "wb").write("#EXTM3U\n#EXTINF:1,x\nD:\\Music\\\u00e9.mp3\n".encode("utf-8"))
        self.assertEqual(m.main(["--old", "D:\\Music", "--new", "/m", "--folder", d]), 0)
        self.assertEqual(open(p, encoding="utf-8").read(), "#EXTM3U\n#EXTINF:1,x\n/m/\u00e9.mp3\n")
        self.assertTrue(os.path.exists(p + ".bak"))

    def test_dry_run_writes_nothing(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "a.m3u")
        open(p, "w").write("D:\\a.mp3\n")
        m.main(["--old", "D:", "--new", "/m", "--folder", d, "--dry-run"])
        self.assertEqual(open(p).read(), "D:\\a.mp3\n")


if __name__ == "__main__":
    unittest.main()
