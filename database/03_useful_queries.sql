USE student_management;

-- 1. Display all students with their department names.
SELECT s.student_id, s.enrollment_no, s.full_name, s.email, d.dept_name
FROM Students s
JOIN Departments d ON s.dept_id = d.dept_id
ORDER BY s.full_name;

-- 2. Search for a student by enrollment number.
SELECT * FROM Students WHERE enrollment_no = 'CSE2024001';

-- 3. List all courses taken by each student.
SELECT s.enrollment_no, s.full_name, c.course_code, c.course_name,
       e.semester, e.academic_year
FROM Enrollments e
JOIN Students s ON e.student_id = s.student_id
JOIN Courses c ON e.course_id = c.course_id
ORDER BY s.full_name, c.course_name;

-- 4. Show marks with student and course details.
SELECT s.enrollment_no, s.full_name, c.course_name,
       m.marks_obtained, m.max_marks, m.exam_type
FROM Marks m
JOIN Enrollments e ON m.enrollment_id = e.enrollment_id
JOIN Students s ON e.student_id = s.student_id
JOIN Courses c ON e.course_id = c.course_id;

-- 5. Average marks by course.
SELECT c.course_name, ROUND(AVG(m.marks_obtained), 2) AS average_marks
FROM Marks m
JOIN Enrollments e ON m.enrollment_id = e.enrollment_id
JOIN Courses c ON e.course_id = c.course_id
GROUP BY c.course_id, c.course_name;

-- 6. Count students in each department (includes departments with zero students).
SELECT d.dept_name, COUNT(s.student_id) AS student_count
FROM Departments d
LEFT JOIN Students s ON d.dept_id = s.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY student_count DESC;

-- 7. Find students scoring above the overall average.
SELECT DISTINCT s.enrollment_no, s.full_name
FROM Students s
JOIN Enrollments e ON s.student_id = e.student_id
JOIN Marks m ON e.enrollment_id = m.enrollment_id
WHERE m.marks_obtained > (SELECT AVG(marks_obtained) FROM Marks);

-- 8. Update a student's email (change the example value as needed).
-- UPDATE Students SET email = 'new.email@example.com'
-- WHERE enrollment_no = 'CSE2024001';

-- 9. Delete a student (related enrollments and marks are deleted automatically).
-- DELETE FROM Students WHERE enrollment_no = 'CSE2024002';
