def resolve(document, pointer):
    if pointer == '': return document
    if not pointer.startswith('/'): raise ValueError('invalid pointer')
    node=document
    for raw in pointer[1:].split('/'):
        i=0; token=''
        while i<len(raw):
            if raw[i]=='~':
                if i+1>=len(raw) or raw[i+1] not in '01': raise ValueError('invalid escape')
                token += '~' if raw[i+1]=='0' else '/'; i+=2
            else: token+=raw[i]; i+=1
        if isinstance(node,dict): node=node[token]
        elif isinstance(node,list):
            if not token.isdigit() or (len(token)>1 and token[0]=='0'): raise KeyError(token)
            node=node[int(token)]
        else: raise KeyError(token)
    return node
