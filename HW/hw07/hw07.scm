(define (square n) (* n n))

(define (pow base exp) 'YOUR-CODE-HERE
  (if (= exp 1) 
      base
  (if (even? exp) 
      (square (pow base (/ exp 2)))
  (* base (pow base (- exp 1))))))

(define (repeatedly-cube n x)
  (if (zero? n)
      x
      (begin (define y (* x x x)) (repeatedly-cube (- n 1) y))))

(define (cddr s) (cdr (cdr s)))

(define (cadr s) 'YOUR-CODE-HERE
  (begin 
    (if (null? s) 
        nil)
    (if (null? (cdr s))
        nil)
    (car (cdr s))))
  

(define (caddr s) 'YOUR-CODE-HERE
  (begin 
    (if (null? s)
        nil)
    (if (null? (cdr s))
        nil)
    (if (null? (cdr (cdr s)))
        nil)
    (car (cdr (cdr s)))))
