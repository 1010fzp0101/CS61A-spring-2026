(define (caar x) (car (car x)))
(define (cadr x) (car (cdr x)))
(define (cadar x) (car (cdr (car x))))
(define (cdar x) (cdr (car x)))
(define (cddr x) (cdr (cdr x)))

;; Problem 14
;; Returns a list of two-element lists
(define (enumerate s)
  ; BEGIN PROBLEM 14
  (define (helper s i) 
  (if (null? s) 
      (list)
  (append (list (list i (car s))) (helper (cdr s) (+ i 1)))))
  (helper s 0)
  ; END PROBLEM 14
  )


;; Problem 15

;; Return the value for a key in a dictionary list
(define (get dict key)
  ; BEGIN PROBLEM 15
  (if (null? dict) 
      #f
  (if (eq? key (caar dict)) 
      (cadar dict)
  (get (cdr dict) key)))
  ; END PROBLEM 15
  )

;; Return a dictionary list with a (key value) pair
(define (set dict key val)
  ; BEGIN PROBLEM 15
  (define (helper dict key val have) 
    (if (null? dict) 
        (if (= have 0)  
            (list (list key val))
        (list))
    (if (eq? key (caar dict))
        (append (list (list key val)) (helper (cdr dict) key val 1))
    (append (list (car dict)) (helper (cdr dict) key val have)))
  ))
  (helper dict key val 0)
  ; END PROBLEM 15
  )

;; Problem 16

;; implement solution-code
(define (solution-code problem solution)
  ; BEGIN PROBLEM 16
  (define (helper s)
    (if (not (null? (cdr s)))
        (append (list (car s)) (helper (cdr s)))
    (if (not (list? (car s)))
        (if (eq? (car s) '_____)
          (list solution)
        (list (car s)))
    (list (helper (car s))))))
  (helper problem)
  ; END PROBLEM 16
  )
