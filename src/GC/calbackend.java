
package GC;
import java.awt.Color;
import javax.swing.JFrame;
import javax.swing.JTextField;

public class calbackend {
   public String divide(int a, int b) {
    if (b == 0) {
        return "Divide by 0 Error";
    } else {
        int result = a / b;
        return Integer.toString(result);
    }
}
   public  void exitApp(){
       System.exit(0);
   }
  public void ClearField(JTextField t1,JTextField t2,JTextField t3,JTextField t4){
       t1.setText("");
       t2.setText("");
       t3.setText("");
       t4.setText("");
   }
  public  void CloseFrame(JFrame f){
      f.setVisible(false);
   }
   public void ChangeBackgroundcolor(JTextField t1,JTextField t2,JTextField t3,JTextField t4){
       t1.setBackground(Color.CYAN);
       t2.setBackground(Color.CYAN);
      t3.setBackground(Color.CYAN);
      t4.setBackground(Color.CYAN);

   }

}
