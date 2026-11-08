function make_array(rows,columns,fill)
    array a[]
    for i=0 to rows
        a.append([])
        for j=0 to columns
            a[i].append(fill)
    return a

function show_array(a)
    for i=0 to a.length
    print(a[i])
