(define-macro (assign sym1 sym2 expr1 expr2)
  `(begin
     (define ,sym1 ,expr1)
     (define ,sym2 ,(expr expr2))))

(assign x y (+ 1 1) 3)
(assign x y y x)
(expect x 3)
(expect y 2)

(define-macro (switch expr cases)
  `(begin
	(define val , expr)
	,(cons
	'YOUR-CODE-HERE
  'cond
	(map (lambda (case) (cons
			`(equal? ,expr ,(car cases))
			(cdr case)))
		cases) nil)))
