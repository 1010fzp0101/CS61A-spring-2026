(define (ascending? s) 'YOUR-CODE-HERE
    (if (null? s) 
        #t
    (if (null? (cdr s))
        #t
    (if (> (car s) (car (cdr s)))
        #f
    (ascending? (cdr s))))))

(define (my-filter pred s) 'YOUR-CODE-HERE
    (if (null? s)
        (list)
    (if (pred (car s)) 
        (append (list (car s)) (my-filter pred (cdr s)))
    (my-filter pred (cdr s)))))

(define (interleave lst1 lst2) 'YOUR-CODE-HERE
    (if (null? lst1)
        lst2
    (if (null? lst2)
        lst1
    (append (list (car lst1)) 
            (interleave lst2 (cdr lst1))))))

(define (no-repeats s) 'YOUR-CODE-HERE
    (define (helper s result)
        (if (null? s)
            result
        (if (not (null? (filter (lambda (x) (= x (car s))) result)))
            (helper (cdr s) result)
        (helper (cdr s) (append result (list (car s)))))))
    (helper s (list)))
