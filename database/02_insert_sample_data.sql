USE student_management;

INSERT IGNORE INTO Departments (dept_name) VALUES
('Computer Science and Engineering'),
('Electronics and Communication'),
('Mechanical Engineering'),
('Civil Engineering');

INSERT IGNORE INTO Students
(enrollment_no, full_name, email, phone, dept_id, admission_year) VALUES
('CSE2024001', 'Aarav Sharma', 'aarav@example.com', '9876500001',
 (SELECT dept_id FROM Departments WHERE dept_name = 'Computer Science and Engineering'), 2024),
('CSE2024002', 'Diya Verma', 'diya@example.com', '9876500002',
 (SELECT dept_id FROM Departments WHERE dept_name = 'Computer Science and Engineering'), 2024),
('ECE2024001', 'Kabir Mehta', 'kabir@example.com', '9876500003',
 (SELECT dept_id FROM Departments WHERE dept_name = 'Electronics and Communication'), 2024),
('ME2023001', 'Anaya Singh', 'anaya@example.com', '9876500004',
 (SELECT dept_id FROM Departments WHERE dept_name = 'Mechanical Engineering'), 2023);

INSERT IGNORE INTO Courses (course_code, course_name, credits, dept_id) VALUES
('CSE301', 'Database Management Systems', 4,
 (SELECT dept_id FROM Departments WHERE dept_name = 'Computer Science and Engineering')),
('CSE302', 'Data Structures and Algorithms', 4,
 (SELECT dept_id FROM Departments WHERE dept_name = 'Computer Science and Engineering')),
('CSE303', 'Python Programming', 3,
 (SELECT dept_id FROM Departments WHERE dept_name = 'Computer Science and Engineering')),
('ECE301', 'Digital Electronics', 3,
 (SELECT dept_id FROM Departments WHERE dept_name = 'Electronics and Communication'));

INSERT IGNORE INTO Enrollments
(student_id, course_id, semester, academic_year, enrolled_on)
SELECT s.student_id, c.course_id, 5, '2026-2027', '2026-08-01'
FROM Students s CROSS JOIN Courses c
WHERE (s.enrollment_no = 'CSE2024001' AND c.course_code IN ('CSE301', 'CSE302'))
   OR (s.enrollment_no = 'CSE2024002' AND c.course_code IN ('CSE301', 'CSE303'))
   OR (s.enrollment_no = 'ECE2024001' AND c.course_code = 'ECE301');

INSERT IGNORE INTO Marks (enrollment_id, marks_obtained, max_marks, exam_type)
SELECT e.enrollment_id,
       CASE c.course_code
           WHEN 'CSE301' THEN 88.00
           WHEN 'CSE302' THEN 79.00
           WHEN 'CSE303' THEN 91.00
           WHEN 'ECE301' THEN 84.00
       END,
       100.00,
       'End Semester'
FROM Enrollments e
JOIN Courses c ON c.course_id = e.course_id;
