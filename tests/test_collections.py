import json
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
import numpy as np
from knowledge import Knowledge, build, markup_sections
from tests.regression_index import regression_database, regression_store

class QueryEncoder:
    """Stands in for fastembed's query encoder: every query maps to one fixed vector."""
    def __init__(self,vector):self.vector=np.asarray(vector,dtype=np.float32)
    def query_embed(self,query):return iter([self.vector])

RST='''KokkosBlas::gemm
################

.. code:: c++

   void gemm(const char transA[], const char transB[]);

Parameters
==========

transA controls the transpose operation.

Example
=======

.. literalinclude:: ../../examples/gemm.cpp
'''

class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        (self.root/'api.rst').write_text(RST)
        (self.root/'gemm.cpp').write_text('void example() { KokkosBlas::gemm("N", "N"); }\n')
        entries=[]
        for library,version in [('kokkos','snapshot-test'),('kokkos-kernels','5.2.2'),('esmf','8.9.1'),('nws-hpc-standards','11.0.0'),('jedi','snapshot-test'),('ccpp','snapshot-test'),('ccpp-scm','snapshot-test'),('pytorch','2.14'),('pytorch-forecasting','1.0.0'),('dask','2026.8.0'),('dask-jobqueue','0.9.0'),('ecflow','5.19.0'),('ufs-weather-model','P8b'),('mom6','snapshot-main'),('cice','6.6.3'),('fv3','202604'),('mpas','snapshot-test'),('uwtools','snapshot-main'),('fms','2026.03'),('rdhpcs','snapshot-test')]:
            entries.append({'name':'same-name','path':'api.rst','library':library,'version':version,'kind':'documentation'})
        entries.append({'name':'includes','path':'gemm.cpp','library':'kokkos-kernels','version':'5.2.2','kind':'example'})
        self.manifest=self.root/'corpus.json';self.manifest.write_text(json.dumps({'sources':entries}))
        self.db=self.root/'index.sqlite3';build(self.manifest,self.db);self.store=Knowledge(self.db)
    def tearDown(self):self.temp.cleanup()
    def test_library_isolation(self):
        for library in ('esmf','kokkos','kokkos-kernels','nws-hpc-standards','jedi','ccpp','ccpp-scm','pytorch','pytorch-forecasting','dask','dask-jobqueue','ecflow','ufs-weather-model','mom6','cice','fv3','mpas','uwtools','fms','rdhpcs'):
            hits=self.store.search('KokkosBlas::gemm','documentation',library=library)
            self.assertTrue(hits);self.assertTrue(all(hit['library']==library for hit in hits))
    def test_rst_section_code_and_include(self):
        hit=self.store.search('KokkosBlas::gemm','documentation',library='kokkos-kernels')[0]
        result=self.store.get(hit['id'],include_subsections=True)
        self.assertIn('void gemm(',result['text']);self.assertIn('transA controls',result['text'])
        self.assertEqual(len(result['included_code']),1)
        self.assertIn('void example()',self.store.get(result['included_code'][0]['id'])['text'])
    def test_multiple_versions_require_explicit_choice(self):
        manifest=json.loads(self.manifest.read_text())
        manifest['sources'].append({'name':'same-name','path':'api.rst','library':'kokkos-kernels','version':'5.1.0','kind':'documentation'})
        self.manifest.write_text(json.dumps(manifest));build(self.manifest,self.db)
        with self.assertRaises(ValueError):self.store.search('gemm',library='kokkos-kernels')
        hits=self.store.search('gemm',library='kokkos-kernels',version='5.2.2')
        self.assertTrue(all(h['version']=='5.2.2' for h in hits))
    def test_markdown_fence_not_heading(self):
        text='# API\n```cpp\n# not-a-heading\nvoid x();\n```\n## Arguments\nint x\n'
        units=markup_sections(text,'api.md','','.md')
        self.assertEqual([u['title'] for u in units],['API','Arguments'])
        self.assertIn('# not-a-heading',units[0]['text'])
    def test_rst_under_markdown_extension_is_split_into_sections(self):
        # Upstream sometimes ships reStructuredText as `.md` (RDHPCS "Using GCP.md").
        text='Using GCP\n=========\n\nCopy data.\n\nSmartsites\n----------\n\nPrefix a site.\n\nTransfers\n---------\n\n.. code-block:: bash\n\n   gcp -v a b\n'
        units=markup_sections(text,'Using GCP.md','','.md')
        self.assertEqual([u['title'] for u in units],['Using GCP','Smartsites','Transfers'])
        self.assertEqual(units[1]['parent'],units[0]['id'])
        self.assertIn('gcp -v a b',units[2]['text'])
    def test_markdown_without_headings_stays_one_unit(self):
        units=markup_sections('Just a short note.\nNo headings here.\n','README.md','','.md')
        self.assertEqual(len(units),1);self.assertTrue(units[0]['title'].startswith('Full source file'))
    def test_atx_headings_win_over_underlines_in_markdown(self):
        text='# Real\n\nbody\n\nNot a heading\n------------\n\nmore\n'
        self.assertEqual([u['title'] for u in markup_sections(text,'a.md','','.md')],['Real'])

ROOT=Path(__file__).resolve().parents[1]
@unittest.skipUnless((ROOT/'kokkos-lock.json').exists(),'Kokkos corpus not imported')
class KokkosReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.store=regression_store()
    def test_core_api_section(self):
        hit=self.store.search('Kokkos::parallel_for','documentation',library='kokkos')[0]
        result=self.store.get(hit['id'],include_subsections=True)
        self.assertIn('Kokkos::parallel_for',result['text'])
        self.assertIn('functor',result['text'])
        self.assertTrue(result['version'].startswith('snapshot-'))
        self.assertIn(result['provenance']['revision'],result['url'])
    def test_view_parent_section_is_discoverable(self):
        hit=self.store.search('Kokkos::View','documentation',library='kokkos')[0]
        result=self.store.get(hit['id'],include_subsections=True)
        self.assertEqual(hit['title'],'``View``')
        self.assertIn('cpp:class::',result['text'])
        self.assertIn('DataType',result['text'])
    def test_explicit_api_names_return_their_own_reference_page_first(self):
        # Not subview (its function and type pages tie) or create_mirror_view (heading is create_mirror[_view]).
        for name in ('parallel_for','parallel_reduce','deep_copy','RangePolicy','TeamPolicy','MDRangePolicy','View'):
            with self.subTest(name=name):
                hit=self.store.search(f'Kokkos::{name}','documentation',library='kokkos')[0]
                self.assertEqual(hit['title'].replace('`',''),name)
    def test_explicit_api_name_matching_ignores_case(self):
        hit=self.store.search('kokkos::view','documentation',library='kokkos')[0]
        self.assertEqual(hit['title'],'``View``')
    def test_each_api_named_in_one_query_ranks_ahead_of_prose(self):
        hits=self.store.search('Kokkos::View Kokkos::deep_copy','documentation',limit=2,library='kokkos')
        self.assertEqual({hit['title'].replace('`','') for hit in hits},{'View','deep_copy'})
    def test_view_heading_wins_in_hybrid_mode_when_semantic_search_prefers_the_overview(self):
        # The searches above are lexical-only because the regression index has no vectors, but the
        # shipped index is hybrid. Reproduce Kokkos::View there: the semantic channel puts the overview
        # page first and does not retrieve the bare View heading at all.
        with tempfile.TemporaryDirectory() as directory:
            database=Path(directory)/'hybrid.sqlite3'
            shutil.copy(regression_database(),database)
            con=sqlite3.connect(database);rows=[];found={'overview':0,'heading':0}
            for unit_id,title,source in con.execute("SELECT id,title,source FROM units WHERE library='kokkos'"):
                if title=='View and related' and source.endswith('API/core/View.rst'):vector=(1,0,0);found['overview']+=1
                elif title=='``View``' and source.endswith('API/core/view/view.rst'):vector=(-1,0,0);found['heading']+=1
                else:vector=(0,1,0)
                rows.append((unit_id,'stub',np.asarray(vector,dtype=np.float32).tobytes()))
            # If a corpus refresh renames either page this test would pass without testing anything.
            self.assertEqual(found,{'overview':1,'heading':1},'fixture pages not found; update this test')
            con.executemany('INSERT INTO vectors(unit_id,model,vector) VALUES (?,?,?)',rows)
            con.executemany('INSERT INTO embedding_meta(key,value) VALUES (?,?)',[('model','stub'),('dimensions','3')])
            con.commit();con.close()
            store=Knowledge(database);store._embedder=QueryEncoder((1,0,0))
            hits=store.search('Kokkos::View','documentation',library='kokkos')
            self.assertEqual(hits[0]['title'],'``View``')
    def test_kernel_signatures_examples_and_release(self):
        for name in ('KokkosBlas::gemm','KokkosSparse::spmv'):
            hit=self.store.search(name,'documentation',library='kokkos-kernels')[0]
            result=self.store.get(hit['id'],include_subsections=True)
            self.assertIn('template',result['text'])
            self.assertEqual(result['version'],'5.2.2')
            self.assertIn('Example',result['text'])
    def test_external_examples_are_available(self):
        hits=self.store.search('KokkosLapack::geqrf','documentation',library='kokkos-kernels',limit=8)
        included=[]
        for hit in hits:included.extend(self.store.get(hit['id'],include_subsections=True)['included_code'])
        self.assertTrue(included)
        self.assertTrue(all(h['library']=='kokkos-kernels' for h in included))

@unittest.skipUnless((ROOT/'standards-lock.json').exists(),'NWS/JEDI corpus not imported')
class StandardsReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.store=regression_store()
    def test_nws_environment_variables(self):
        lock=json.loads((ROOT/'standards-lock.json').read_text())
        revision=lock['nws-hpc-standards']['commit'];version=lock['nws-hpc-standards']['version']
        hits=self.store.search('Standard Environment Variables','documentation',library='nws-hpc-standards',version=version)
        self.assertTrue(hits)
        self.assertTrue(all(h['version']==version for h in hits))
        section=self.store.get(hits[0]['id'],include_subsections=True)
        self.assertIn('PACKAGEROOT',section['text'])
        self.assertIn(revision,section['provenance']['url'])
    def test_jedi_obsgroup_conventions(self):
        lock=json.loads((ROOT/'standards-lock.json').read_text())
        revision=lock['jedi']['commit'];version=lock['jedi']['version']
        hits=self.store.search('ObsGroup','documentation',library='jedi',version=version)
        self.assertTrue(hits)
        self.assertTrue(all(h['version']==version for h in hits))
        section=self.store.get(hits[0]['id'],include_subsections=True)
        self.assertIn('ObsGroup',section['text'])
        self.assertIn(revision,section['provenance']['url'])
    def test_ccpp_scheme_templates_resolve_as_included_code(self):
        lock=json.loads((ROOT/'standards-lock.json').read_text())
        revision=lock['ccpp']['commit'];version=lock['ccpp']['version']
        hits=self.store.search('Compliant Physics Parameters','documentation',6,library='ccpp',version=version)
        self.assertTrue(hits)
        page=[h for h in hits if h['source'].endswith('CompliantPhysicsParams.rst')][0]
        names=set();offset=0
        while True:
            result=self.store.get(page['id'],offset,include_subsections=True,max_characters=32000)
            names.update(i['source'].split('/')[-1] for i in result['included_code'])
            self.assertEqual([m for m in result['missing_included_code'] if m.split('/')[-1] in ('scheme_template.F90','scheme_template.meta')],[])
            if result['next_offset'] is None:break
            offset=result['next_offset']
        self.assertEqual(names,{"scheme_template.F90","scheme_template.meta"})
        self.assertIn(revision,self.store.get(page['id'])['provenance']['url'])
    def test_ccpp_auxiliary_files_are_whole_file_units(self):
        for query,suffix in (('prolog','.inc'),('ccpp_physics','.txt')):
            hits=self.store.search(query,'documentation',8,library='ccpp')
            self.assertTrue([h for h in hits if h['source'].endswith(suffix)],f'no {suffix} unit for {query}')
    def test_ccpp_scm_cases_resolve_as_included_code(self):
        lock=json.loads((ROOT/'standards-lock.json').read_text())
        revision=lock['ccpp-scm']['commit'];version=lock['ccpp-scm']['version']
        hits=self.store.search('Case Setup','documentation',6,library='ccpp-scm',version=version)
        self.assertTrue(hits)
        section=self.store.get(hits[0]['id'],include_subsections=True)
        self.assertIn(revision,section['provenance']['url'])

@unittest.skipUnless((ROOT/'corpus.catalog.json').exists() and (ROOT/'standards-lock.json').exists() and (ROOT/'kokkos-lock.json').exists(),'Full corpus not imported')
class PrototypeAndCcppCountTests(unittest.TestCase):
    def test_counts_isolated_to_new_sources(self):
        import sqlite3
        con=sqlite3.connect(f'file:{regression_database()}?mode=ro',uri=True)
        counts={(r[0],r[1],r[2]):r[3] for r in con.execute('SELECT library,version,kind,count(*) FROM units GROUP BY 1,2,3')}
        con.close()
        self.assertEqual(counts[('esmf','8.9.1','documentation')],2085)
        self.assertEqual(counts[('esmf','8.9.1','implementation')],356)
        self.assertEqual(counts[('esmf','8.9.1','example')],1039)
        self.assertEqual(counts[('kokkos','snapshot-3cf2e0638b24','documentation')],1610)
        self.assertEqual(counts[('kokkos-kernels','5.2.2','documentation')],595)
        self.assertEqual(counts[('kokkos-kernels','5.2.2','example')],46)
        self.assertEqual(counts[('nws-hpc-standards','11.0.0','documentation')],22)
        self.assertEqual(counts[('jedi','snapshot-7cd222915252','documentation')],1900)
        self.assertEqual(counts[('ccpp','snapshot-a2f65334fda9','documentation')],137)
        self.assertEqual(counts[('ccpp','snapshot-a2f65334fda9','example')],3)
        self.assertEqual(counts[('ccpp-scm','snapshot-a52680b01306','documentation')],92)
        self.assertEqual(counts[('ccpp-scm','snapshot-a52680b01306','example')],3)
