from after import SortStrategy, STRATEGIES, execute, cli

class RecentSort(SortStrategy):
    def sort(self, results): return sorted(results,key=lambda r:(-r['mtime'],r['name']))

EXTENDED={**STRATEGIES,'recent':RecentSort}

def run(folder,keyword,mode,history,now=None):
    return execute(folder,keyword,mode,history,EXTENDED,now)

if __name__=='__main__': cli(run)
