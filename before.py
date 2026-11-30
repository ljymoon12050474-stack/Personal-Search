from common import *

def sort_results(results, mode):
    if mode == 'name': return sorted(results,key=lambda r:r['name'])
    return sorted(results,key=lambda r:(-r['count'],r['name']))

def run(folder, keyword, mode, history, now=None):
    validate_input(folder,keyword,mode,('name','relevance'))
    results=sort_results(search_documents(load_documents(folder),keyword),mode)
    save_history(history,keyword,mode,results,now)
    return results

if __name__=='__main__': cli(run)
