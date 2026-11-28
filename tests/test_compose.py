import sys, unittest, warnings
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from compose import contain, compose, validate_copy

class TestCompose(unittest.TestCase):
    def test_vertical(self):
        im=contain(Image.new('RGB',(300,400),'red'))
        self.assertEqual(im.size,(1536,1024)); self.assertEqual(im.getpixel((768,0)),(255,0,0)); self.assertNotEqual(im.getpixel((0,0)),(255,0,0))
    def test_wide(self):
        im=contain(Image.new('RGB',(800,300),'blue'))
        self.assertEqual(im.getpixel((0,512)),(0,0,255)); self.assertNotEqual(im.getpixel((0,0)),(0,0,255))
    def test_output(self):
        source=Image.new('RGB',(400,300),'red'); toy=Image.new('RGB',(900,600),'white')
        with warnings.catch_warnings():
            warnings.simplefilter('ignore'); out=compose(source,toy,'GARDEN WALKER','White Tee','A soft vinyl collectible inspired by a sunny garden portrait.')
        self.assertEqual(out.size,(1536,2048)); self.assertEqual(out.crop((0,0,1536,1024)).tobytes(),contain(source).tobytes())
    def test_invalid_copy(self):
        with self.assertRaises(ValueError): validate_copy('ONE','note','Too short',0)
    def test_wrong_toy_ratio(self):
        with self.assertRaises(ValueError): compose(Image.new('RGB',(10,10)),Image.new('RGB',(10,10)),'GARDEN WALKER','White Tee','A soft vinyl collectible inspired by a sunny garden portrait.')
