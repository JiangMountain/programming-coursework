import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.io.PrintWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Scanner;

public class StudentGradeSystem {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // ========== 学生信息录入 ==========
        System.out.println("========== 欢迎使用学生成绩管理系统 ==========");

        // TODO 1：使用 print 输出提示信息（不换行），让用户输入学生姓名。请输入学生姓名：
        System.out.print("请输入学生姓名：");

        String studentName = scanner.nextLine();

        // TODO 2：使用 print 输出提示信息（不换行），让用户输入年级。请输入年级（大一/大二/大三）：
        System.out.print("请输入年级（大一/大二/大三）：");

        String grade = scanner.nextLine();

        // TODO 3：使用 print 输出提示信息（不换行），让用户输入成绩。请输入成绩（0-100）：。
        System.out.print("请输入成绩（0-100）：");

        int score = scanner.nextInt();


        // ========== 任务1：基本输出 ==========
        System.out.println("\n========== 任务1：学生信息确认 ==========");

        // TODO 4：使用 println 输出学生信息（姓名、年级、成绩）
        // 要求格式：学生信息：姓名=张三，年级=大一，成绩=85
        System.out.println("学生信息：姓名=" + studentName + "，年级=" + grade + "，成绩=" + score);

        // TODO 5：使用 print 分段输出相同的信息（至少分成3次print）
        //输出格式：学生信息：姓名=张三，年级=大一，成绩=85
        System.out.print("学生信息：姓名=" + studentName);
        System.out.print("，年级=" + grade);
        System.out.print("，成绩=" + score);
        System.out.println();   // 补一个换行，让后续输出整齐

        // TODO 6：使用 printf 输出相同的信息（使用%s、%d等格式符）
        System.out.printf("学生信息：姓名=%s，年级=%s，成绩=%d%n", studentName, grade, score);

        // TODO 7：检查成绩是否合法（0-100）
        // 如果不合法，直接输出提示，中止程序
        if (score < 0 || score > 100) {
            System.out.println("成绩不合法！成绩必须在 0-100 之间。程序结束。");
            scanner.close();
            return;   // 中止程序
        }

        // ========== 合法才继续执行以下任务 ==========

        // ========== 任务2：格式化输出成绩单 ==========
        System.out.println("\n========== 任务2：成绩单 ==========");
        // 计算等级
        String level;
        if (score >= 90) level = "A";
        else if (score >= 80) level = "B";
        else if (score >= 70) level = "C";
        else if (score >= 60) level = "D";
        else level = "F";

        String status = (score >= 60) ? "及格" : "不及格";

        // TODO 8：输出表头（要求整齐对齐，使用 printf）
        // 格式：序号   姓名       年级   成绩   等级   状态
        // 序号占4位左对齐，姓名占8位左对齐，年级占4位左对齐，成绩占5位左对齐，等级占4位左对齐，状态占6位左对齐
        System.out.printf("%-4s%-8s%-4s%-5s%-4s%-6s%n", "序号", "姓名", "年级", "成绩", "等级", "状态");

        // 输出分隔线
        System.out.println("---------------------------");

        // TODO 9：输出学生信息（使用 printf，要求对齐）
        System.out.printf("%-4d%-8s%-4s%-5d%-4s%-6s%n", 1, studentName, grade, score, level, status);

        // TODO 10：【警告】学生 XXX 成绩不及格（XX分），需要补考！
        if (score < 60) {
            System.out.printf("【警告】学生 %s 成绩不及格（%d分），需要补考！%n", studentName, score);
        }

        // ========== 任务3：统计信息 ==========
        System.out.println();
        System.out.println("========== 任务3：统计信息 ==========");

        // TODO 11：输出成绩分析（使用 printf）
        // 要求：成绩等级 = XX，状态 = XX
        System.out.printf("成绩等级 = %s，状态 = %s%n", level, status);

        // TODO 12：计算并输出提升建议
        // 如果成绩低于60分，计算需要提升多少分才能及格（到60分）
        // 使用 printf 输出，保留整数
        if (score < 60) {
            int need = 60 - score;
            System.out.printf("提升建议：还需要提升 %d 分才能及格。%n", need);
        } else {
            System.out.println("提升建议：成绩已及格，继续保持！");
        }

        // TODO 13：使用 String.format 生成成绩报告字符串并输出
        // 报告内容包含：姓名、年级、成绩、等级、状态
        String report = String.format("姓名：%s，年级：%s，成绩：%d，等级：%s，状态：%s",
                studentName, grade, score, level, status);

        System.out.println("=========成绩报告=========");
        System.out.println(report);
        System.out.println("=========================");


        // ========== 任务4：成绩检查合格处理 ==========
        System.out.println("\n========== 任务4：成绩检查 ==========");

        // TODO 14：检查成绩合法（这里已经在前面检查过，可再提示一次）
        System.out.println("成绩合法，继续处理。");

        // TODO 15：根据成绩输出评价（使用if多分支结构和 printf）
        // 成绩 >= 90：优秀，继续保持！
        // 成绩 >= 80：良好，再接再厉！
        // 成绩 >= 70：中等，继续努力！
        // 成绩 >= 60：及格，还需加油！
        // 成绩 < 60：不及格，要加倍努力！
        if (score >= 90) {
            System.out.printf("评价：优秀，继续保持！%n");
        } else if (score >= 80) {
            System.out.printf("评价：良好，再接再厉！%n");
        } else if (score >= 70) {
            System.out.printf("评价：中等，继续努力！%n");
        } else if (score >= 60) {
            System.out.printf("评价：及格，还需加油！%n");
        } else {
            System.out.printf("评价：不及格，要加倍努力！%n");
        }


        // ========== 任务5：日期时间输出 ==========
        System.out.println("\n========== 任务5：成绩单生成时间 ==========");
        LocalDateTime now = LocalDateTime.now();

        // TODO 16：使用 %t 格式符输出生成时间（格式：yyyy-MM-dd HH:mm:ss）
        System.out.printf("生成时间：%tF %tT%n", now, now);
        // 或者更精确写法：
        // System.out.printf("生成时间：%tY-%tm-%td %tH:%tM:%tS%n", now, now, now, now, now, now);

        // TODO 17：使用 %t 格式符输出中文格式时间（yyyy年MM月dd日 HH时mm分ss秒）
        System.out.printf("中文时间：%tY年%tm月%td日 %tH时%tM分%tS秒%n",
                now, now, now, now, now, now);

        // TODO 18：使用 DateTimeFormatter 输出时间
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
        System.out.println("DateTimeFormatter 输出：" + now.format(formatter));


        // ========== 任务6：文件输出 ==========
        System.out.println("\n========== 任务6：导出成绩单 ==========");

        // TODO 19：使用 PrintWriter 将成绩单保存到文件
        // 文件名格式：学生姓名_成绩单.txt
        // 文件内容包含：学生信息、成绩、等级、状态、生成时间
        String fileName = studentName + "_成绩单.txt";
        try (PrintWriter writer = new PrintWriter(new FileWriter(fileName))) {
            writer.println("========== 学生成绩单 ==========");
            writer.println("姓名：" + studentName);
            writer.println("年级：" + grade);
            writer.println("成绩：" + score);
            writer.println("等级：" + level);
            writer.println("状态：" + status);
            writer.println("生成时间：" + now.format(formatter));
            writer.println("================================");
            System.out.println("成绩单已成功保存到文件：" + fileName);
        } catch (IOException e) {
            System.out.println("文件保存失败：" + e.getMessage());
        }


        // ========== 任务7：二次查询 ==========
        System.out.println("\n========== 任务7：成绩查询 ==========");

        // TODO 20：询问用户是否要修改成绩
        // 使用 print 输出提示：是否修改成绩？(y/n)
        System.out.print("是否修改成绩？(y/n)：");

        scanner.nextLine(); // 消耗 nextInt() 遗留的换行符
        String choice = scanner.nextLine();

        // TODO 21：如果用户输入y，重新输入成绩并更新统计信息
        // 使用if判断，如果choice.equals("y")，则：
        // - 使用print提示输入新成绩
        // - 更新score变量
        // - 重新计算等级和状态
        // - 使用printf输出更新后的信息
        if (choice.equalsIgnoreCase("y")) {
            System.out.print("请输入新成绩（0-100）：");
            score = scanner.nextInt();

            // 重新计算等级和状态
            if (score >= 90) level = "A";
            else if (score >= 80) level = "B";
            else if (score >= 70) level = "C";
            else if (score >= 60) level = "D";
            else level = "F";

            status = (score >= 60) ? "及格" : "不及格";

            System.out.printf("更新后信息：姓名=%s，年级=%s，成绩=%d，等级=%s，状态=%s%n",
                    studentName, grade, score, level, status);
        }


        // ========== 任务8：再见信息 ==========
        System.out.println("\n========== 程序结束 ==========");

        // TODO 22：使用 printf 输出结束信息，包含学生姓名
        // 格式：感谢 XXX 使用本系统，再见！
        System.out.printf("感谢 %s 使用本系统，再见！%n", studentName);

        scanner.close();
    }
}