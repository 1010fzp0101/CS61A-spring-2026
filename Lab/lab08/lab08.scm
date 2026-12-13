(define (over-or-under num1 num2) 'YOUR-CODE-HERE
  (cond ((< num1 num2) -1)
        ((= num1 num2) 0)
        (else 1)))

(define (composed f g) 'YOUR-CODE-HERE
  (lambda (x) (f (g x))))

(define (repeat f n) 'YOUR-CODE-HERE
  (lambda (x) 
    (if (= 1 n) 
        (f x)
        ((repeat f (- n 1)) (f x))
    )
  )
)

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) 'YOUR-CODE-HERE
  (cond 
    ((or (zero? a) (zero? b)) 0)
    ((zero? (modulo (max a b) (min a b))) (min a b))
    (else (gcd (min a b) (modulo (max a b) (min a b))))
  )
)

(define (exp b n)
  (define (helper n so-far) "YOUR CODE HERE"
    (if (= n 0) 
        so-far
        (helper (- n 1) (* so-far b))))
  (helper n 1))

(define (swap s) 'YOUR-CODE-HERE
  (define (helper lis so-far) 
    (cond 
      ((= (length lis) 0) so-far)
      ((= (length lis) 1) (append so-far (list (car lis))))
      (else (helper (cdr (cdr lis)) (append so-far (list (car (cdr lis)) (car lis)))))
    )
  )
  (helper s '())
)

(define (make-adder num) 'YOUR-CODE-HERE
  (lambda (x) (+ x num))  
)
