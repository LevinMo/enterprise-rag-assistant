import unittest
from pathlib import Path
from rag import Index, load_documents, answer, Chunk
class RetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index=Index(load_documents(Path(__file__).resolve().parents[1]/'documents'))
    def test_hotel(self):
        result,refs=answer(self.index,'Obergrenze Hotelübernachtungen')
        self.assertIn('130 Euro',result); self.assertIn('reiserichtlinie',refs[0]['source'])
    def test_mfa(self): self.assertIn('Mehrfaktorauthentifizierung',answer(self.index,'MFA Unternehmenskonten')[0])
    def test_unknown(self): self.assertEqual(answer(self.index,'Quantenverschränkung Marskolonie')[1],[])
    def test_empty(self): self.assertEqual(Index([]).search('hello'),[])
    def test_order(self):
        hits=Index([Chunk('a','hotel hotel kosten'),Chunk('b','hotel zug')]).search('hotel kosten')
        self.assertEqual(hits[0][0].source,'a')
    def test_citations(self):
        result,refs=answer(self.index,'Reisekostenabrechnungen'); self.assertTrue(refs); self.assertIn('[1]',result)
if __name__=='__main__': unittest.main()
