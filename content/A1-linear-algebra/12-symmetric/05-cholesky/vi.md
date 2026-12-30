---
title: Chiếc khuôn hai nửa
form: 2
quote: "Đánh rơi nửa trên của một ma trận. Ai nhặt được xin cứ giữ, nhà có gương rồi."
by: "Sổ đồ thất lạc của xưởng gốm"
---

Oliver được phép làm một chiếc bình, và cậu làm y như ông Frederick, chỉ khác một điều. Mỗi kiểu bình, ông Frederick có một chiếc khuôn riêng. Đó là khối thạch cao rỗng, tách được thành hai nửa. Ép đất sét vào cả hai nửa, khép lại, đến khi mở ra thì đã có một chiếc bình đứng đó.

Hôm thứ hai trong tuần, Oliver khắc nửa bên trái, một đầu đường ghép là nửa cái miệng, đầu kia là nửa cái quai. Sang thứ ba, cậu khắc nửa bên phải. Cậu lấy compa đo nửa đầu rồi chép lại không sai một li. Đến thứ tư, cậu và ông Frederick mở khuôn. Hai nửa giống hệt nhau, và hỏng chính là vì thế. Cả hai đều có mặt ghép ở bên phải. Muốn khép khuôn, cậu đã phải xoay một nửa đi nửa vòng, và quai của nửa này rơi đúng vào chỗ miệng của nửa kia. Thành ra ở cả hai đầu, nửa cái miệng gặp nửa cái quai.

![Hình 1. Hai chiếc bình nhìn từ trên xuống. Oliver làm một nửa hai lần giống hệt nhau. Ở bình của ông Frederick, nửa phải là ảnh trong gương của nửa trái.](figs/01-vi.svg)

::: {.verse}
**Chiếc bình của Oliver**

| Thứ hai khắc một nửa,
| Vừa gọn lại vừa xinh.
| Thứ ba khắc y hệt,
| Thế là đủ một bình.
|
| Nửa này định rót nước,
| Nửa kia lại là quai.
| Xoay xuôi rồi xoay ngược,
| Rót chẳng được cho ai.
|
| Hai nửa giống nhau quá,
| Rắc rối chính là đây:
| Hai chiếc găng tay trái
| Đeo sao vừa hai tay?
:::

Ông Frederick lấy trên kệ xuống một chiếc bình của mình rồi đặt ngón tay lên đường ghép. Đường ấy chạy qua chính giữa quai và chính giữa miệng bình. Làm nửa thứ hai, ông không bao giờ chép lại nửa thứ nhất. Ông đặt nửa thứ nhất trước gương, thấy gì trong gương thì khắc đúng như thế.

Ông cũng muốn đúc một ma trận theo cách đó. Chiếc bát nào cũng có ma trận $A=R^{\mathsf T}R$, gồm một nửa và ảnh trong gương của nó. Nhưng tìm một nửa ấy ở đâu?

## Một nửa để trống một bên

Có nhiều nửa như thế. Với chiếc bát $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, ta từng có một nửa gồm ba hàng, và còn có thể làm ra những nửa khác. Alice muốn tìm nửa nào ít phải tính nhất. Ma trận có sẵn một đường ghép là đường chéo chính. Vậy cô tìm một nửa $L$ chỉ có số trên đường ghép và bên dưới đường ghép, còn bên trên toàn số $0$. Ma trận như thế gọi là **ma trận tam giác dưới**. Từ đây, "một nửa" của $A$ là nói thừa số $L$ này, chứ không phải nửa số ô của $A$. Ảnh trong gương $L^{\mathsf T}$ thì có số ở bên trên. Dùng một nửa hai lần, $L$ nhân $L$, thì không được: phía trên đường ghép lại toàn số $0$. Liệu như vậy có đủ không? Cô thử với hai hàng, chỗ nào chưa biết thì đặt chữ:

$$\begin{pmatrix}4&2\\2&3\end{pmatrix}=\begin{pmatrix}a&0\\b&c\end{pmatrix}\begin{pmatrix}a&b\\0&c\end{pmatrix}$$

Hãy nhân vế phải ra, từng vị trí một. Góc trên bên trái là $a\cdot a$ và phải bằng $4$, nên $a=2$. Ngay bên dưới là $b\cdot a$ và phải bằng $2$, nên $b=1$. Góc dưới bên phải là $b\cdot b+c\cdot c$ và phải bằng $3$. Đã có $1$, còn thiếu $2$, nên $c=\sqrt2\approx1{,}41$.

![Hình 2. Ma trận và hai nửa của nó. Số 0 là phần để trống của mỗi nửa, đường chéo chính là đường ghép.](figs/02-vi.svg)

Mỗi phương trình chỉ có một số chưa biết. Ta đặt các số $0$ ở đó chính vì vậy. Đi qua các vị trí theo đúng thứ tự thì mọi số khác trong phương trình đều đã biết rồi. Góc trên bên phải cho $a\cdot b=2$, giống hệt góc dưới bên trái, vì ma trận đối xứng.

Ở phương trình $a\cdot a=4$, ta cũng có thể chọn $-2$. Hãy quy ước các số trên đường chéo chính của $L$ đều dương, khi đó bước nào cũng chỉ có một lựa chọn. Cách tách này gọi là **phân rã Cholesky** $A=LL^{\mathsf T}$. Đó chính là $A=R^{\mathsf T}R$ của những chiếc bát, với $R=L^{\mathsf T}$.

## Ba hàng

Với ma trận lớn hơn, ta làm hết cột này đến cột khác. Các cột của $L^{\mathsf T}$ là các hàng của $L$, nên mỗi số của $A$ là tích vô hướng của hai hàng trong $L$. Trước hết, trừ đi phần của những cột đã xong. Sau đó, trên đường chéo chính thì khai căn, dưới đường chéo chính thì chia. Alice làm với

$$A=\begin{pmatrix}4&2&2\\2&5&3\\2&3&6\end{pmatrix}$$

| Bước | Vị trí trong $A$ | Phần đã biết | Phần còn lại | Số mới trong $L$ |
|---|---|---|---|---|
| 1 | hàng 1, cột 1: $4$ | $0$ | $4$ | $\sqrt4=2$ |
| 2 | hàng 2, cột 1: $2$ | $0$ | $2$ | $2/2=1$ |
| 3 | hàng 3, cột 1: $2$ | $0$ | $2$ | $2/2=1$ |
| 4 | hàng 2, cột 2: $5$ | $1\cdot1$ | $4$ | $\sqrt4=2$ |
| 5 | hàng 3, cột 2: $3$ | $1\cdot1$ | $2$ | $2/2=1$ |
| 6 | hàng 3, cột 3: $6$ | $1\cdot1+1\cdot1$ | $4$ | $\sqrt4=2$ |

![Hình 3. Một nửa của ma trận hiện ra dần theo từng cột. Số trong vòng tròn xám cho biết thứ tự sáu bước.](figs/03-vi.svg)

Hãy thử lại. Hàng $3$ nhân hàng $2$ của $L$ là $1\cdot1+1\cdot2+2\cdot0=3$, đúng như phải thế. Còn mỗi hàng nhân với chính nó thì ra số trên đường chéo chính của $A$: $4$, rồi $1+4=5$, rồi $1+1+4=6$. Nhờ vậy ta còn biết thêm một điều có ích: ở hàng ba, số lớn nhất cũng chỉ đến $\sqrt6$. Trong phép khử thông thường, nếu chia cho một số nhỏ thì các số có thể phình ra rất lớn, và phải đổi chỗ các hàng để sai số khỏi tăng. Ở đây chẳng số nào phình ra được, nên khỏi phải đổi chỗ hàng nào.

## Khi khuôn vỡ

Oliver muốn xem khi nào thì hỏng việc, và cậu đã có sẵn một ma trận: $\begin{pmatrix}1&2\\2&3\end{pmatrix}$. Mọi số trong đó đều dương. Hai bước đầu là $\sqrt1=1$ và $2/1=2$. Vị trí cuối cần $3$, nhưng $2\cdot2=4$ đã có ở đó rồi. Còn lại $-1$, mà số này không có căn bậc hai thực.

Đó không phải là lỗi của cách làm. Nếu các số trên đường chéo chính của $L$ đều dương thì theo cánh cửa thứ ba, $LL^{\mathsf T}$ là ma trận của một chiếc bát. Vậy ma trận nào không phải là bát thì phải hỏng ở đâu đó, và nó hỏng đúng lúc khai căn. Các số dưới dấu căn chính là những phần tử trụ của cánh cửa thứ năm. Với ma trận của Oliver, phép khử lấy hàng hai trừ đi $2$ lần hàng một, và $3$ trở thành $3-2\cdot2=-1$. Vẫn là phép trừ ấy. Nếu các số này đều dương, ta biết đó là bát, mà lại có luôn một nửa. Vì thế, khi cần biết một ma trận có xác định dương hay không, máy tính không đi tìm trị riêng. Nó cứ bắt tay vào tìm $L$, gặp số dưới dấu căn không dương thì dừng.

Còn nếu dưới dấu căn là số $0$? Ma trận $\begin{pmatrix}1&3\\3&9\end{pmatrix}$ để lại $9-3\cdot3=0$ ở vị trí cuối. Đây không phải bát mà là máng. Nó vẫn có một nửa, $\begin{pmatrix}1&0\\3&0\end{pmatrix}$, nhưng nửa này có số $0$ nằm ngay trên đường ghép. Nếu ma trận lớn hơn, bước tiếp theo sẽ phải chia cho $0$.

## Hai cầu thang

Có một nửa rồi thì làm được gì? Giải được hệ phương trình. Lấy $A\mathbf x=\mathbf b$ với $\mathbf b=(8;10;11)$, tức là đi tìm điểm thấp nhất của một chiếc bát có ba biến số. Bây giờ $A$ là $L$ nhân $L^{\mathsf T}$. Vậy trước hết tìm $\mathbf y$ sao cho $L\mathbf y=\mathbf b$, sau đó tìm $\mathbf x$ sao cho $L^{\mathsf T}\mathbf x=\mathbf y$.

| Đi xuống với $L$ | | Đi lên với $L^{\mathsf T}$ | |
|---|---|---|---|
| $2y_1=8$ | $y_1=4$ | $2x_3=2$ | $x_3=1$ |
| $y_1+2y_2=10$ | $y_2=3$ | $2x_2+x_3=3$ | $x_2=1$ |
| $y_1+y_2+2y_3=11$ | $y_3=2$ | $2x_1+x_2+x_3=4$ | $x_1=1$ |

![Hình 4. Xuống một cầu thang rồi lên cầu thang kia. Mỗi bậc chỉ có một số mới. Cầu thang bên phải bắt đầu từ bậc dưới cùng.](figs/04-vi.svg)

Ở đây cũng vậy, mỗi dòng chỉ có một số mới, nên không phải khử gì cả. Nếu ngày mai có một $\mathbf b$ khác, hai nửa vẫn còn trên kệ, chỉ cần đi lại hai cầu thang.

| Công việc với ma trận $1000$ hàng | Số phép cộng và phép nhân |
|---|---|
| Phép khử thông thường | khoảng $667$ triệu |
| Phân rã Cholesky | khoảng $333$ triệu |
| Hai cầu thang, cho mỗi $\mathbf b$ mới | khoảng $2$ triệu |

Phân rã Cholesky chỉ tốn một nửa công vì không hề đụng đến nửa trên của $A$. Nguy hiểm cũng nằm ở đó. Đưa cho nó $\begin{pmatrix}4&9\\2&3\end{pmatrix}$, nó chỉ đọc $4$, $2$ và $3$. Nó vẫn trả lời, nhưng đó là câu trả lời cho một ma trận khác, ma trận có số $2$ ở cả hai vị trí. Vậy trước khi bắt đầu, hãy kiểm tra xem ma trận có đối xứng không.

## Người bận nhất đứng cuối

Các ma trận lớn trong thực tế phần nhiều là trống. Một tấm lưới lò xo có một nghìn điểm thì mỗi điểm chỉ nối với vài điểm khác, mọi vị trí còn lại đều là $0$. Giá mà một nửa của nó cũng trống như vậy. Điều này tùy vào thứ tự.

Hãy hình dung tám người viết thư cho nhau. Một người viết cho tất cả, còn những người kia chỉ viết cho người ấy. Hãy thử trước với ba người. Ở ma trận thứ nhất, người bận nhất đứng đầu; ở ma trận thứ hai, người ấy đứng cuối:

$$\begin{pmatrix}4&2&2\\2&5&0\\2&0&6\end{pmatrix}\qquad\begin{pmatrix}5&0&2\\0&6&2\\2&2&4\end{pmatrix}$$

Ở ma trận thứ nhất, hãy xem số $0$ tại hàng $3$, cột $2$. Cột đầu của $L$ có số $1$ ở cả hai hàng, nên còn lại $0-1\cdot1=-1$, và $L$ nhận số $-1/2$ vào đó. Ở ma trận thứ hai, số $0$ nằm tại hàng $2$, cột $1$. Chưa có gì phải trừ, nên số $0$ vẫn là $0$. Với tám người, thứ tự đầu làm $21$ chỗ trống bị lấp, còn thứ tự sau thì giữ nguyên mọi chỗ trống. Hệ phương trình và nghiệm thì vẫn thế.

![Hình 5. Cùng một ma trận xếp theo hai thứ tự, bên dưới là một nửa của nó. Ô màu cam vốn là chỗ trống. Xếp người bận nhất xuống cuối thì không còn ô cam nào.](figs/05-vi.svg)

Với tấm lưới có một triệu điểm, thứ tự tốt hay xấu quyết định máy tính có chứa nổi một nửa ấy hay không.

## Những chấm nghiêng về một phía

Một nửa của ma trận còn dùng được vào một việc nữa, chẳng dính gì đến phương trình. Máy tính có thể gieo ra những số ngẫu nhiên không liên quan gì đến nhau. Nhưng hãy nghĩ đến thời tiết: hai thị trấn cạnh nhau thường ấm lên trong cùng một ngày. Làm sao tạo ra những số ngẫu nhiên đi cùng nhau đúng mức như ta muốn?

Lấy hai số ngẫu nhiên độc lập $z_1$ và $z_2$. Trung bình của chúng bằng $0$, và ta chọn cỡ của chúng sao cho trung bình của $z_1^2$ và của $z_2^2$ bằng $1$. Rồi tính $\mathbf x=L\mathbf z$. Với ma trận ở Hình 2, ta có

$$x_1=2z_1\qquad\text{và}\qquad x_2=z_1+\sqrt2\,z_2$$

Cả hai đều chứa $z_1$, nên chúng hay cùng lớn. Lớn cùng nhau đến mức nào? Tích $z_1z_2$ có trung bình bằng $0$, vì phần dương và phần âm bù trừ cho nhau. Do đó trung bình của $x_1^2=4z_1^2$ là $4$, của $x_1x_2$ là $2$, của $x_2^2$ là $1+2=3$. Đó đúng là các số của $A$.

![Hình 6. Bên trái: 200 cặp số ngẫu nhiên độc lập. Bên phải: chính các cặp ấy sau khi nhân với một nửa của ma trận. Đám chấm nghiêng về một phía.](figs/06-vi.svg)

Ta chọn bảng số $A$, và một nửa của nó tạo ra những con số khớp với bảng. Nhờ cách ấy, người ta thử trước được cả nghìn mùa đông, cả nghìn ngày xấu trên thị trường chứng khoán, khi chưa ngày nào xảy ra.

## Con đường đã đi

![Hình 7. Từ chiếc bát đến một nửa của nó, và ba việc mà một nửa ấy làm được.](figs/07-vi.svg)

Vậy với ma trận, thứ đóng vai căn bậc hai là một nửa đi kèm ảnh trong gương. Chiếc bát nào cũng có một nửa như thế, và ta tìm ra nó theo từng cột một.

::: {.verse}
**Chỉ làm một nửa**

| Nửa trên khỏi phải tính chi,
| Soi gương là có, việc gì nhọc công.
| Góc đầu, khai một căn xong,
| Đem chia cả cột, thong dong từng hàng.
| Đến hàng sau, nhớ rõ ràng:
| Trừ bình phương đã, rồi sang lấy căn.
| Còn dương thì viết tiếp dần,
| Hết dương thì nghỉ, chẳng cần thức đêm.
| Đủ rồi, xuống hết bậc thềm,
| Quay lên, nghiệm sẽ hiện thêm từng phần.
:::

Ông Frederick giữ lại chiếc bình của Oliver. Bình đứng ở cửa sổ, mỗi đầu nửa cái miệng, nửa cái quai, và khách nào vào cũng hỏi mua. Hôm sau ông thử một loại đất sét mới. Ông cầm mép một tấm đất tròn mà kéo, và nó không còn tròn nữa. Có một hướng nó giãn nhiều hơn mọi hướng khác. Ông xoay tấm đất, kéo lại, mà vẫn không tìm ra đó là hướng nào. Các trị riêng sẽ cho biết, nhưng chỉ vì việc này mà phải tìm hết chúng sao? Một ma trận kéo mạnh nhất về hướng nào?

## Bí mật toán học

> **Phân rã Cholesky.** Cho $A$ là ma trận thực, đối xứng và xác định dương. Khi đó có đúng một ma trận tam giác dưới $L$ với các số dương trên đường chéo chính sao cho
> $$A=LL^{\mathsf T}$$
> Các cột của $L$ được tìm lần lượt với $j=1,\dots,n$:
> $$\begin{gathered}\ell_{jj}=\sqrt{a_{jj}-\ell_{j1}^2-\dots-\ell_{j,j-1}^2}\\[6pt]\ell_{ij}=\dfrac{a_{ij}-\ell_{i1}\ell_{j1}-\dots-\ell_{i,j-1}\ell_{j,j-1}}{\ell_{jj}}\quad(i>j)\end{gathered}$$
> Nếu $A$ đối xứng mà không xác định dương thì với một $j$ nào đó, số dưới dấu căn bằng $0$ hoặc âm.
>
> Để giải $A\mathbf x=\mathbf b$, giải $L\mathbf y=\mathbf b$ rồi giải $L^{\mathsf T}\mathbf x=\mathbf y$.

$a_{ij}$ và $\ell_{ij}$ là các số ở hàng $i$, cột $j$ của $A$ và của $L$. Hai công thức dài chính là các bước trong bảng: trừ đi phần đã biết, rồi khai căn hoặc chia. $L^{\mathsf T}$ là $L$ lật qua đường chéo chính.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A=LL^{\mathsf T}$ | Chiếc bình đúc từ một nửa và ảnh trong gương | Tìm một nửa của ma trận xác định dương |
| Ma trận tam giác dưới | Cầu thang, bên trên để trống | Mỗi dòng chỉ có một số mới |
| Số dưới dấu căn | Chiếc khuôn giữ được hay vỡ | Kiểm tra xem có phải là bát không |
| Hai hệ tam giác | Xuống cầu thang rồi lại lên | Giải nhanh với mỗi $\mathbf b$ mới |
| Thứ tự các hàng | Người bận nhất đứng cuối | Giữ cho chỗ trống vẫn trống |
| $\mathbf x=L\mathbf z$ | Đám chấm tròn nghiêng về một phía | Tạo những số ngẫu nhiên đi cùng nhau |

## Thử nghĩ xem

1. Tìm một nửa của $\begin{pmatrix}9&3\\3&5\end{pmatrix}$, rồi dùng nó để giải $A\mathbf x=(12;8)$.
2. Điều gì xảy ra với $\begin{pmatrix}1&3\\3&9\end{pmatrix}$? Đây là loại mặt nào?
3. Hai người cùng tính $L$ cho một ma trận mà ra kết quả khác nhau. Cả hai đều thử lại và thấy $LL^{\mathsf T}=A$. Sao lại có chuyện ấy?

::: {.answers}
**Lời giải.** 1. $L=\begin{pmatrix}3&0\\1&2\end{pmatrix}$. Đi xuống: $3y_1=12$ cho $y_1=4$, rồi $4+2y_2=8$ cho $y_2=2$. Đi lên: $2x_2=2$ cho $x_2=1$, rồi $3x_1+1=4$ cho $x_1=1$. 2. Dưới dấu căn thứ hai là $9-3\cdot3=0$. Dạng toàn phương là $(x+3y)^2$, vậy đây là máng chứ không phải bát. 3. Khi khai căn, hai người chọn dấu khác nhau. Nếu đổi dấu cả một cột của $L$ thì tích không đổi. Nếu đòi các số trên đường chéo chính đều dương thì chỉ có một $L$.
:::

## Ghi chú lịch sử

**Người sĩ quan và cách làm gọn.** André-Louis Cholesky là một sĩ quan Pháp làm nghề đo đạc đất đai. Năm 1905, ông về cơ quan bản đồ của quân đội. Ở đó người ta đang tìm một cách vừa đơn giản, vừa nhanh, vừa chính xác để khớp cả một lưới tam giác lớn bằng phương pháp bình phương tối thiểu. Ông đã nghĩ ra cách ấy. Mùa đông 1907 sang 1908, ông đo các tam giác giữa tuyết trên núi đảo Crete. Ông mất vì vết thương ngày 31 tháng 8 năm 1918. Năm 1924, thiếu tá Benoit, một đồng đội, công bố phương pháp này, nhưng ít ai để ý. Mãi đến năm 1948, Fox, Huskey và Wilkinson mới khảo sát nó trong một bài báo.

*Nguồn: MacTutor, Đại học St Andrews, tiểu sử André-Louis Cholesky.*
