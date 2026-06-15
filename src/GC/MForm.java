
package GC;

//import java.awt.GridLayout;
import javax.swing.*;
import java.awt.*;
import java.awt.event.*;

public class MForm {
    JFrame f=new JFrame();
    JLabel l1=new JLabel("N1");
    JLabel l2=new JLabel("Operator");
    JLabel l3=new JLabel("N2");
    JLabel l4=new JLabel("Result");
    
    JTextField t1=new JTextField();
    JTextField t2=new JTextField();
    JTextField t3=new JTextField();
    JTextField t4=new JTextField();
    
    JButton b1=new JButton("+");
    JButton b2=new JButton("-");
    JButton b3=new JButton("*");
    JButton b4=new JButton("/");
    
    JButton b5=new JButton("Exit App");
    JButton b6=new JButton("Clear Text Field");
    JButton b7=new JButton("Close Frame");
    JButton b8=new JButton("Change Background Color of text Fields");
    
    GridLayout g1= new GridLayout(4,4);
    calbackend cb=new  calbackend();
    MForm(){
        f.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        f.setSize(800,800);
        f.setLocation(600,100);
        f.setLayout(g1);
       
       f.add(l1);  
       f.add(l2);  
       f.add(l3);  
       f.add(l4);  
       
       f.add(t1);  
       f.add(t2);  
       f.add(t3);  
       f.add(t4);  
       
       f.add(b1);  
       f.add(b2);  
       f.add(b3); 
       f.add(b4);  
       f.add(b5);  
       f.add(b6);  
       f.add(b7);
       f.add(b8);
       
       EH h1=new EH();
       
        b1.addMouseListener(h1);               
         b2.addMouseListener(h1);
           b3.addMouseListener(h1);
            b4.addMouseListener(h1);
                b5.addMouseListener(h1);               
         b6.addMouseListener(h1);
           b7.addMouseListener(h1);
            b8.addMouseListener(h1);
            f.setVisible(true);
    }
    class EH extends MouseAdapter{
        
        
        public void mouseClicked(MouseEvent e){
            if(e.getSource()==b1){
               t1.setBackground(Color.yellow);
                t3.setBackground(Color.yellow);
                 t2.setBackground(Color.pink);
                  t4.setBackground(Color.white);
                String s1=t1.getText();
                String s2=t3.getText();
                int n1=Integer.parseInt(s1);
                int n2=Integer.parseInt(s2);
                int s=n1+n2;
                String  s3=Integer.toString(s);
                
                t2.setText("+");
                t4.setText(s3);
            }
            
            else if(e.getSource()==b2){
                 t1.setBackground(Color.yellow);
                t3.setBackground(Color.yellow);
                 t2.setBackground(Color.pink);
                  t4.setBackground(Color.white);
                
            String s1=t1.getText();
            String s2=t3.getText();
            int n1=Integer.parseInt(s1);
            int n2=Integer.parseInt(s2);
            int s = n1-n2;
            String s3=  Integer.toString(s);
            t2.setText("-");
            t4.setText(s3);
        }
            
            
            
                    else if(e.getSource()==b3){
                 t1.setBackground(Color.yellow);
                t3.setBackground(Color.yellow);
                 t2.setBackground(Color.pink);
                  t4.setBackground(Color.white);
                
            String s1=t1.getText();
            String s2=t3.getText();
            int n1=Integer.parseInt(s1);
            int n2=Integer.parseInt(s2);
            int s = n1*n2;
            String s3=  Integer.toString(s);
            t2.setText("*");
            t4.setText(s3);
        }
            
                             else if(e.getSource()==b4){
                                 try{
                 t1.setBackground(Color.yellow);
                t3.setBackground(Color.yellow);
                 t2.setBackground(Color.pink);
                  t4.setBackground(Color.white);
                
            String s1=t1.getText();
            String s2=t3.getText();
            int n1=Integer.parseInt(s1);
            int n2=Integer.parseInt(s2);
            
            String result=cb.divide(n1,n2);
            
            t2.setText("/");
            t4.setText(result);
                                 }
                                 
         catch(NumberFormatException ex){
             t4.setText("invalid input");
         } 
                                 
                                 
        } else if(e.getSource() ==b5){
            cb.exitApp();
        
        }
            else if(e.getSource() ==b6){
            cb.ClearField(t1,t2,t3,t4);
        
     }     else if(e.getSource() ==b7){
            cb.CloseFrame(f);
        }  else if(e.getSource() ==b8){
            cb.ChangeBackgroundcolor(t1,t2,t3,t4);
        }    
    }
    }

}