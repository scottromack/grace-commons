// Runs a CQL program headless and prints each declared object CQL computed, in program
// order: `== <kind> <name>` and the object's own text. CQL's AqlCmdLine prints only
// queries (as SQL); a schema colimit needs its schema and its mappings read back.
// Build: javac -cp cql.jar -d . CqlPrint.java   Run: java -cp cql.jar:. CqlPrint <file.cql>
import catdata.Program;
import catdata.cql.exp.*;
import java.nio.file.*;

public class CqlPrint {
    public static void main(String[] args) throws Exception {
        String src = Files.readString(Path.of(args[0]));
        Program<Exp<?>> prog = AqlParserFactory.getParser().parseProgram(src);
        AqlEnv env = new AqlEnv(prog);
        env.typing = new AqlTyping(prog, false);
        AqlMultiDriver driver = new AqlMultiDriver(prog, env);
        driver.start();
        // the driver computes into its own environment (AqlCmdLine reads driver.env the same way)
        if (env.exn != null || !driver.exn.isEmpty()) {
            RuntimeException ex = env.exn != null ? env.exn : driver.exn.get(0);
            System.err.println("CQL error: " + ex.getMessage());
            System.exit(1);
        }
        env = driver.env;
        if (env.exn != null) {
            System.err.println("CQL error: " + env.exn.getMessage());
            System.exit(1);
        }
        for (String n : prog.order) {
            Exp<?> e = prog.exps.get(n);
            System.out.println("== " + e.kind() + " " + n);
            System.out.println(String.valueOf(env.get(e.kind(), n)).trim());
        }
    }
}
