from common import *
from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, results): pass

class NameSort(SortStrategy):
    def sort(self, results): return sorted(results,key=lambda r:r['name'])

class RelevanceSort(SortStrategy):
    def sort(self, results): return sorted(results,key=lambda r:(-r['count'],r['name']))

class SearchService:
    def __init__(self, strategy): self.strategy=strategy
    def search(self, documents, keyword):
        return self.strategy.sort(search_documents(documents,keyword))

STRATEGIES={'name':NameSort,'relevance':RelevanceSort}

def execute(folder,keyword,mode,history,strategies,now=None):
    validate_input(folder,keyword,mode,strategies)
    results=SearchService(strategies[mode]()).search(load_documents(folder),keyword)
    save_history(history,keyword,mode,results,now)
    return results

def run(folder,keyword,mode,history,now=None):
    return execute(folder,keyword,mode,history,STRATEGIES,now)

if __name__=='__main__': cli(run)
