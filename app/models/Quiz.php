<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Quiz {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function getByCourse(int $courseId): array|false {
        $stmt = $this->db->prepare("SELECT * FROM quizzes WHERE course_id = ? AND is_published = 1 LIMIT 1");
        $stmt->execute([$courseId]);
        return $stmt->fetch();
    }
    public function getById(int $id): array|false {
        $stmt = $this->db->prepare("SELECT * FROM quizzes WHERE id = ? LIMIT 1");
        $stmt->execute([$id]);
        return $stmt->fetch();
    }
    public function getQuestionsWithOptions(int $quizId): array {
        $stmt = $this->db->prepare("SELECT * FROM questions WHERE quiz_id = ? ORDER BY sort_order");
        $stmt->execute([$quizId]);
        $questions = $stmt->fetchAll();
        foreach ($questions as &$q) {
            // Return options WITHOUT is_correct flag (only revealed server-side after submission)
            $stmt2 = $this->db->prepare("SELECT id, option_text, sort_order FROM answer_options WHERE question_id = ? ORDER BY sort_order");
            $stmt2->execute([$q['id']]);
            $q['options'] = $stmt2->fetchAll();
        }
        return $questions;
    }
    public function getQuestionsWithAnswers(int $quizId): array {
        $stmt = $this->db->prepare("SELECT * FROM questions WHERE quiz_id = ? ORDER BY sort_order");
        $stmt->execute([$quizId]);
        $questions = $stmt->fetchAll();
        foreach ($questions as &$q) {
            $stmt2 = $this->db->prepare("SELECT * FROM answer_options WHERE question_id = ? ORDER BY sort_order");
            $stmt2->execute([$q['id']]);
            $q['options'] = $stmt2->fetchAll();
        }
        return $questions;
    }
    public function getAttemptCount(int $userId, int $quizId): int {
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM quiz_attempts WHERE user_id = ? AND quiz_id = ?");
        $stmt->execute([$userId, $quizId]);
        return (int)$stmt->fetchColumn();
    }
    public function getBestScore(int $userId, int $quizId): array|false {
        $stmt = $this->db->prepare("SELECT * FROM quiz_attempts WHERE user_id = ? AND quiz_id = ? AND completed_at IS NOT NULL ORDER BY score DESC LIMIT 1");
        $stmt->execute([$userId, $quizId]);
        return $stmt->fetch();
    }
    public function getAttemptHistory(int $userId, int $quizId): array {
        $stmt = $this->db->prepare("SELECT * FROM quiz_attempts WHERE user_id = ? AND quiz_id = ? AND completed_at IS NOT NULL ORDER BY started_at DESC");
        $stmt->execute([$userId, $quizId]);
        return $stmt->fetchAll();
    }
    // Server-side scoring — correct answers never sent to client before submission
    public function scoreSubmission(int $quizId, array $submittedAnswers): array {
        $questions = $this->getQuestionsWithAnswers($quizId);
        $totalPoints = 0; $earned = 0; $results = [];
        foreach ($questions as $q) {
            $totalPoints += $q['points'];
            $submitted = (int)($submittedAnswers[$q['id']] ?? 0);
            $correctOption = null;
            $isCorrect = false;
            foreach ($q['options'] as $opt) {
                if ((bool)$opt['is_correct']) { $correctOption = $opt; }
                if ($opt['id'] == $submitted && (bool)$opt['is_correct']) { $isCorrect = true; }
            }
            if ($isCorrect) $earned += $q['points'];
            $results[$q['id']] = ['correct' => $isCorrect, 'correct_option_id' => $correctOption['id'] ?? null, 'explanation' => $q['explanation']];
        }
        $percentage = $totalPoints > 0 ? round(($earned / $totalPoints) * 100, 2) : 0;
        return ['earned' => $earned, 'total' => $totalPoints, 'percentage' => $percentage, 'results' => $results];
    }
    public function saveAttempt(int $userId, int $quizId, float $score, int $maxScore, bool $passed, array $answers): int {
        $stmt = $this->db->prepare("INSERT INTO quiz_attempts (user_id, quiz_id, score, max_score, passed, answers_json, completed_at) VALUES (?,?,?,?,?,?,NOW())");
        $stmt->execute([$userId, $quizId, $score, $maxScore, $passed ? 1 : 0, json_encode($answers)]);
        if ($passed) {
            $userModel = new User();
            $userModel->awardAchievement($userId, 4);
        }
        return (int)$this->db->lastInsertId();
    }
    public function create(array $data): int {
        $stmt = $this->db->prepare("INSERT INTO quizzes (course_id,title,description,passing_score,time_limit_mins,max_attempts) VALUES (?,?,?,?,?,?)");
        $stmt->execute([$data['course_id'],$data['title'],$data['description'],$data['passing_score']??70,$data['time_limit_mins']??null,$data['max_attempts']??3]);
        return (int)$this->db->lastInsertId();
    }
    public function addQuestion(int $quizId, string $question, string $explanation, int $points): int {
        $stmt = $this->db->prepare("INSERT INTO questions (quiz_id, question, explanation, points) VALUES (?,?,?,?)");
        $stmt->execute([$quizId, $question, $explanation, $points]);
        return (int)$this->db->lastInsertId();
    }
    public function addOption(int $questionId, string $text, bool $isCorrect): void {
        $stmt = $this->db->prepare("INSERT INTO answer_options (question_id, option_text, is_correct) VALUES (?,?,?)");
        $stmt->execute([$questionId, $text, $isCorrect ? 1 : 0]);
    }
    public function getStats(): array {
        $stmt = $this->db->query("SELECT COUNT(*) FROM quiz_attempts WHERE completed_at IS NOT NULL"); $total = (int)$stmt->fetchColumn();
        $stmt = $this->db->query("SELECT COUNT(*) FROM quiz_attempts WHERE passed = 1"); $passed = (int)$stmt->fetchColumn();
        $stmt = $this->db->query("SELECT AVG(score) FROM quiz_attempts WHERE completed_at IS NOT NULL"); $avg = round((float)$stmt->fetchColumn(), 1);
        return ['total_attempts' => $total, 'passed' => $passed, 'avg_score' => $avg];
    }
}
