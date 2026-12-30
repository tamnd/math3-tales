---
title: Quả trứng thích nằm theo hướng nào?
form: 2
quote: "Tôi nằm ngay ngắn đấy chứ. Tờ giấy của quý vị mới là thứ nằm xiên."
by: "Quả trứng đá, trả lời qua bưu điện"
---

Quả trứng được gửi đến bằng đường bưu điện, chỉ thiếu mỗi quả trứng. Thùng gỗ to như cái tủ, bên trong đầy rơm, và dưới đáy lớp rơm có một tấm thiếp. Một bảo tàng ở xa có quả trứng bằng đá, quý đến mức không dám cho đi đường. Thế là họ chỉ gửi phương trình của nó, kèm lời đặt làm một chiếc hộp:

$$5x^2+6xy+5y^2=8$$

Mặt sau tấm thiếp ghi rằng đây là đường viền của quả trứng đặt trên bàn, nhìn từ trên xuống; $x$ tính sang phải, $y$ tính lên phía trên tờ giấy, đơn vị là một gang tay, và quả trứng cao hai gang. Trứng này không giống trứng gà có một đầu nhọn. Hai đầu nó tròn như nhau.

Ông Frederick từng đóng hộp cho nhiều thứ, nhưng lần nào món đồ cũng ở ngay trước mặt. Ông đưa tấm thiếp cho Alice và trải một tờ giấy lớn ra sàn. Quả trứng này dài bao nhiêu, rộng bao nhiêu, và nằm theo hướng nào?

## Mỗi điểm một con số

Phương trình này giống như một câu hỏi, đem hỏi điểm nào cũng được. Thay $x$ và $y$ của điểm ấy vào vế trái rồi xem ra bao nhiêu. Ra đúng $8$ thì điểm nằm trên vành quả trứng. Nhỏ hơn $8$ thì điểm ở bên trong, lớn hơn $8$ thì ở bên ngoài.

| Điểm | $5x^2+6xy+5y^2$ | Nằm ở đâu |
|---|---|---|
| $(0;0)$ | $0$ | bên trong, ngay chính giữa |
| $(1;0)$ | $5$ | bên trong |
| $(0;1)$ | $5$ | bên trong |
| $(1;1)$ | $16$ | bên ngoài |
| $(1;-1)$ | $4$ | bên trong |

![Hình 1. Giá trị của biểu thức tại một số điểm trên giấy. Điểm xanh ở trong quả trứng, điểm cam ở ngoài.](figs/01-vi.svg)

Đến dòng thứ ba thì Oliver ngừng tính. Sang phải được năm, lên trên cũng được năm, cậu bảo, vậy quả trứng phía nào cũng rộng như nhau, cứ lấy hộp đựng mũ là vừa. Alice vẫn tính tiếp dòng thứ tư và thứ năm. Sang phải một bước, lên một bước, giá trị đã vọt đến $16$. Sang phải một bước, xuống một bước, giá trị mới là $4$. Vậy quả trứng phải vươn về phía dưới bên phải xa hơn nhiều. Oliver mới dò theo hai mép giấy, mà quả trứng thì có biết gì đến mép giấy.

Hãy nhìn ba số hạng của biểu thức. Số hạng nào cũng có hai tọa độ nhân với nhau: $x$ với $x$, $x$ với $y$, hoặc $y$ với $y$. Một biểu thức như vậy gọi là **dạng toàn phương**. Cứ đi xa gấp đôi theo cùng một hướng thì cả hai thừa số cùng gấp đôi, nên giá trị gấp bốn.

## Số sáu đứng ở đâu?

Bây giờ đến lượt ma trận. Lấy mũi tên $\mathbf x=(x;y)$, cho ma trận $A$ tác động lên nó, rồi nhân vô hướng kết quả với chính $\mathbf x$. Ta được một con số, $\mathbf x\cdot A\mathbf x$. Hai số $5$ đứng trên đường chéo chính của ma trận, một cho $x$ với $x$, một cho $y$ với $y$. Riêng số hạng chứa $xy$ có đến hai vị trí: $x$ với $y$, và $y$ với $x$. Ta chia đều số sáu cho cả hai:

$$5x^2+6xy+5y^2=\mathbf x\cdot A\mathbf x\qquad\text{với}\qquad A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$$

![Hình 2. Bốn vị trí của ma trận. Hai vị trí dành cho số hạng chứa xy chia nhau số 6.](figs/02-vi.svg)

Oliver thì định dồn cả số sáu vào một vị trí và viết số $0$ vào vị trí kia. Giá trị tính ra vẫn thế. Nhưng ma trận sẽ không đối xứng, mà mọi điều ta biết về những góc vuông đều chỉ đúng với ma trận đối xứng. Viết thành hai số ba thì ta được dùng tất cả những điều ấy.

Hôm trước, ông Frederick miết ngón tay cái lên tờ giấy ghi các con số của lò xo và hỏi một bảng số có hình dáng không. Một bảng đối xứng thì có: đó là đường cong gồm mọi điểm mà $\mathbf x\cdot A\mathbf x$ bằng một giá trị chọn trước.

## Trục của quả trứng

Ma trận đối xứng có những phương vuông góc mà dọc theo đó nó chỉ kéo giãn. Ma trận này đưa $(1;1)$ đến $(5+3;3+5)=(8;8)$, và đưa $(1;-1)$ đến $(5-3;3-5)=(2;-2)$. Vậy trị riêng là $8$ ở phương thứ nhất và $2$ ở phương thứ hai. Alice vẽ hai đường thẳng ấy qua chính giữa tờ giấy, rồi đo dọc theo chúng, không đo theo $x$ và $y$ nữa. Gọi $u$ là khoảng đi được dọc theo đường thứ nhất, $v$ là khoảng đi được dọc theo đường thứ hai. Biểu thức dài ngoằng kia trở thành

$$5x^2+6xy+5y^2=8u^2+2v^2$$

Số hạng chứa tích biến mất. Vì sao? Tách $\mathbf x$ thành hai cái bóng trên hai đường ấy. Ma trận nhân một cái bóng với $8$, cái kia với $2$. Sau đó ta nhân vô hướng với $\mathbf x$. Cái bóng thứ nhất dài $u$, nên $8$ lần cái bóng ấy nhân với chính nó là $8u^2$. Tương tự, cái bóng thứ hai cho $2v^2$. Còn bóng này nhân với bóng kia thì bằng $0$, vì chúng vuông góc.

Hai đường ấy là hai **trục chính** của quả trứng. Số hạng $6xy$ vốn không phải là một tính chất của quả trứng. Số hạng ấy chỉ báo rằng quả trứng không nằm dọc theo mép giấy. Xoay tờ giấy bên dưới quả trứng là hết.

![Hình 3. Bên trái: quả trứng trên giấy, với hai trục của tờ giấy. Bên phải: vẫn quả trứng ấy, nhưng tờ giấy đã xoay. Phương trình không còn số hạng chứa tích.](figs/03-vi.svg)

## Chiếc hộp

Oliver vừa nhìn thấy số $8$ và số $2$ là đã cầm cưa. Tám lớn hơn hai, nên cậu đóng hộp thật dài theo phương $(1;1)$ và hẹp theo phương $(1;-1)$. Rồi hai bạn cắt một quả trứng bằng bìa để ướm thử. Quả trứng thò ra cả hai bên, mỗi bên đúng một gang.

Sai ở chỗ nào? Hãy đi từ chính giữa ra dọc theo đường thứ nhất. Ở đó giá trị là $8u^2$. Nó tăng rất dốc, mới đi một gang, $u=1$, đã đến $8$. Trên đường kia giá trị là $2v^2$. Nó tăng thoai thoải, phải đi hai gang, $v=2$, mới đến $8$. Trị riêng lớn nghĩa là đường dốc, mà đường dốc thì chóng đến vành.

![Hình 4. Giá trị khi đi từ giữa ra, dọc theo hai trục. Đường dốc đến 8 sau 1 gang, đường thoải đến 8 sau 2 gang.](figs/04-vi.svg)

Khoảng cách từ tâm đến vành, đo dọc theo một trục, gọi là **bán trục**. Nếu vành ứng với giá trị $c$ thì $\lambda r^2=c$, suy ra

$$r=\sqrt{\frac c\lambda}$$

| Trục | Trị riêng $\lambda$ | Bán trục $\sqrt{8/\lambda}$ | Cả bề ngang quả trứng |
|---|---|---|---|
| $(1;1)$ | $8$ | $1$ gang | $2$ gang |
| $(1;-1)$ | $2$ | $2$ gang | $4$ gang |

![Hình 5. Bên trái: hộp của Oliver dài theo phương có số lớn hơn. Bên phải: hộp vừa khít, dài 4 gang và rộng 2 gang.](figs/05-vi.svg)

::: {.verse}
**Quả trứng than phiền**

| Số lớn làm chiều dài?
| Các cậu đóng nhầm rồi.
| Hộp thế này ngắn quá,
| Thò cả hai đầu tôi.
|
| Số lớn thì dốc đứng,
| Một bước đã đến rìa.
| Số bé thì thoai thoải,
| Chiều dài tôi bên kia!
|
| Xoay chiếc hộp lại nhé,
| Lót thêm ít rơm vàng.
| Suốt từ sáng đến giờ
| Bắt người ta nằm ngang!
:::

Hai trục của quả trứng nằm đúng giữa hai trục $x$ và $y$. Có phải do may mắn không? Đúng vậy. Ấy là vì hai số trên đường chéo chính bằng nhau, đều là $5$. Bảo tàng còn gửi tấm thiếp của quả trứng thứ hai, $5x^2+4xy+2y^2=6$. Ma trận của nó là $\begin{pmatrix}5&2\\2&2\end{pmatrix}$, có trị riêng $6$ trên $(2;1)$ và trị riêng $1$ trên $(-1;2)$. Hai bán trục là $\sqrt{6/6}=1$ và $\sqrt{6/1}\approx2{,}45$. Quả trứng này nằm nghiêng một góc chẳng ai đoán nổi. Vậy mà hai trục của nó vẫn vuông góc.

## Không phải phương trình nào cũng là quả trứng

Giáo sư Abel ngó vào thùng rơm và bảo rằng bảo tàng gặp may. Có những tấm thiếp cũng viết kiểu ấy mà không ai đóng nổi hộp.

Đo theo hai trục của mình, dạng toàn phương nào cũng là $\lambda_1u^2+\lambda_2v^2$. Giả sử số ở vế phải là số dương, như trên các tấm thiếp của ta. Khi ấy chỉ cần xem dấu của hai trị riêng là biết đường cong thuộc loại nào. Cả hai dương thì đi phía nào giá trị cũng tăng, và vành khép kín: đó là **đường elip**, hoặc đường tròn nếu hai số bằng nhau. Nếu một trong hai số là số âm thì dọc theo trục của số ấy, giá trị cứ giảm mãi. Đường cong đi luôn không về, và gồm hai nhánh: đó là **đường hypebol**. Nếu một số bằng $0$ và số kia dương thì dọc theo trục của số $0$, giá trị không thay đổi, và ta được hai đường thẳng song song. Còn nếu cả hai đều âm thì không điểm nào có giá trị dương.

![Hình 6. Năm ma trận đối xứng và những điểm mà dạng toàn phương bằng 1, phía dưới là hai trị riêng. Tờ cuối cùng để trống.](figs/06-vi.svg)

Nhiều khi không cần tính trị riêng cũng biết dấu của chúng. Với ma trận cỡ $2\times2$, **định thức** $ac-b^2$ của $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ bằng tích hai trị riêng, còn $a+c$ bằng tổng của chúng. Điều này có trong truyện 8.2, *Phương trình tìm những mũi tên đặc biệt*.

| $ac-b^2$ | Dấu của hai trị riêng | Đường cong ứng với một giá trị dương |
|---|---|---|
| lớn hơn $0$, và $a+c>0$ | cùng dương | đường elip hoặc đường tròn |
| lớn hơn $0$, và $a+c<0$ | cùng âm | không có điểm nào |
| nhỏ hơn $0$ | một dương, một âm | đường hypebol |
| bằng $0$, và $a+c>0$ | một dương, một bằng $0$ | hai đường thẳng song song |

Với quả trứng, ta có $5\cdot5-3^2=16$ và $5+5=10$. Đó là một đường elip, và ông Frederick có thể biết điều này từ trước khi mua gỗ.

Còn một điều dễ nhầm nữa. Ta cũng có thể dùng $A$ như một cỗ máy dời các điểm, và cỗ máy ấy cũng biến đường tròn thành đường elip. Nhưng đường elip đó dài theo phương $(1;1)$, vì ở phương ấy cỗ máy kéo giãn gấp $8$. Quả trứng của ta lại ngắn theo phương này. Hình thứ nhất cho biết các điểm đi đến đâu, hình thứ hai cho biết những điểm nào có giá trị $8$. Hai hình chung trục, nhưng hình này dài ở đâu thì hình kia ngắn ở đó.

![Hình 7. Một ma trận, hai cách dùng. Bên trái: nơi nó đưa các điểm của đường tròn nhỏ đến, và số lần kéo giãn dọc theo mỗi trục. Bên phải: những điểm có giá trị 8, và hai bán trục.](figs/07-vi.svg)

Quả trứng đá còn có chiều cao. Gọi $z$ là độ cao tính từ tâm, cả quả trứng là $5x^2+6xy+5y^2+8z^2=8$. Bây giờ $\mathbf x$ có ba tọa độ, ma trận có ba hàng, và có ba trục đôi một vuông góc, trục nào cũng có bán trục $\sqrt{c/\lambda}$ của mình. Bán trục thứ ba là $\sqrt{8/8}=1$, nên quả trứng cao $2$ gang, đúng như tấm thiếp ghi. Thêm bao nhiêu chiều thì quy tắc vẫn vậy. Nhờ thế, người ta dùng nó cả ở những nơi không ai vẽ nổi hình nữa. Đến Chương 14, số đo của cả một vườn hoa cũng sẽ có trục chính theo cách này.

## Con đường đã đi

![Hình 8. Từ phương trình đến chiếc hộp. Dòng đầu mỗi ô là sự vật, dòng sau là việc cần làm với nó.](figs/08-vi.svg)

Chiếc hộp lên đường đến bảo tàng: dài $4$ gang, rộng $2$ gang, cao $2$ gang, trên nắp có mũi tên chỉ từ góc trên bên trái xuống góc dưới bên phải. Quả trứng này thích nằm như vậy. Oliver viết bản hướng dẫn đi kèm.

::: {.verse}
**Hình dáng của một bảng số**

| Bảng kia bốn số nằm im,
| Bên trong quả trứng lim dim ngủ say.
| Muốn tìm hai trục, nhớ ngay:
| Phương riêng kẻ trước, lần tay mà dò.
| Số to, trục ngắn co ro,
| Riêng con số bé duỗi cho thật dài.
| Số âm thì chạy ra ngoài,
| Đường cong đi mãi, chẳng ai đón về.
| Gặp 0, thẳng tắp hai lề,
| Song song chạy mãi, chẳng kề được nhau.
:::

Ngay trong tuần ấy bảo tàng gửi thêm một thùng nữa. Lần này họ đặt một chiếc đĩa để múc xúp, và trong rơm vẫn chỉ có một tấm thiếp. Alice tính ra hai trị riêng. Một số là $3$, số kia mang dấu trừ. Ông Frederick đã đặt đất sét lên bàn xoay mất rồi. Một dấu trừ thì gây ra chuyện gì cho đĩa xúp?

## Bí mật toán học

> **Dạng toàn phương** hai biến là $ax^2+2bxy+cy^2=\mathbf x\cdot A\mathbf x$ với ma trận đối xứng $A=\begin{pmatrix}a&b\\b&c\end{pmatrix}$. Với $n$ biến, đó là $\mathbf x\cdot A\mathbf x=\mathbf x^{\mathsf T}A\mathbf x$, trong đó $A$ là ma trận đối xứng cỡ $n\times n$.
>
> **Trục chính.** Cho $\mathbf q_1,\dots,\mathbf q_n$ là các vector riêng của $A$, độ dài $1$, đôi một vuông góc, với các trị riêng $\lambda_1,\dots,\lambda_n$, và đặt $u_i=\mathbf q_i\cdot\mathbf x$. Khi đó
> $$\mathbf x\cdot A\mathbf x=\lambda_1u_1^2+\dots+\lambda_nu_n^2$$
>
> **Bán trục.** Nếu mọi $\lambda_i>0$ và $c>0$ thì các điểm thỏa mãn $\mathbf x\cdot A\mathbf x=c$ tạo thành một đường elip (khi $n=2$) hoặc một mặt elipxôit (khi $n=3$). Bán trục theo phương $\mathbf q_i$ dài $\sqrt{c/\lambda_i}$.

$u_i$ là tọa độ của điểm dọc theo trục thứ $i$, vậy $u_1$ và $u_2$ chính là $u$ và $v$ trong truyện. Số $2$ đứng trước $b$ là lý do ta phải chia đôi con số đứng trước $xy$. Trong $\mathbf x^{\mathsf T}A\mathbf x$, mũi tên được viết một lần thành hàng, một lần thành cột.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dạng toàn phương | Mỗi điểm trên giấy có một con số | Mô tả quả trứng, chiếc bát hay một khoản chi phí |
| Ma trận đối xứng của dạng | Hai vị trí chia nhau số sáu | Dùng được mọi điều đã biết về ma trận đối xứng |
| Trục chính | Tờ giấy xoay, quả trứng nằm yên | Bỏ được số hạng chứa tích |
| Bán trục $\sqrt{c/\lambda}$ | Đường dốc là đường ngắn | Tìm chiều dài và chiều rộng |
| Dấu của trị riêng | Kệ hàng có quả trứng, hai nhánh cong, hai đường thẳng | Biết loại đường cong trước khi vẽ |

## Thử nghĩ xem

1. Một quả trứng có phương trình $3x^2-2xy+3y^2=8$. Ma trận của nó là gì, nó nằm theo hướng nào, hai bán trục dài bao nhiêu?
2. $x^2+6xy+y^2=1$ là loại đường cong nào? Không cần tính trị riêng.
3. Bảo tàng viết thư đính chính: phương trình của quả trứng trong truyện là $5x^2+6xy+5y^2=32$. Chiếc hộp phải thay đổi ra sao?

::: {.answers}
**Lời giải.** 1. Ma trận là $\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$, có trị riêng $2$ trên $(1;1)$ và trị riêng $4$ trên $(1;-1)$. Quả trứng dài theo phương $(1;1)$, hai bán trục là $\sqrt{8/2}=2$ và $\sqrt{8/4}\approx1{,}41$. 2. Đường hypebol, vì $1\cdot1-3^2=-8$ là số âm, nên hai trị riêng trái dấu. 3. Giá trị gấp bốn nên mọi khoảng cách gấp đôi. Hộp phải dài $8$ gang và rộng $4$ gang. Quả trứng vẫn nằm theo hướng cũ.
:::

## Ghi chú lịch sử

**Trái Đất nằm thế nào?** Trái Đất có phải là một khối elipxôit dẹt ở hai cực không? Newton và Huygens cho là phải. Năm 1736, Viện Hàn lâm Paris cử một đoàn đến Lapland để đo một độ kinh tuyến. Maupertuis dẫn đầu, và trong đoàn có Alexis Clairaut, lúc lên đường chưa tròn 23 tuổi. Mùa hè họ bị côn trùng tấn công, mùa đông họ chịu rét, và trên đường về họ bị đắm tàu ở biển Baltic. Các bản ghi số đo thì vẫn còn nguyên. Ngày 20 tháng 8 năm 1737, Maupertuis báo cáo trước Viện Hàn lâm rằng Trái Đất quả là dẹt. Năm 1743, Clairaut công bố phần lý thuyết trong một cuốn sách về hình dạng Trái Đất.

*Nguồn: MacTutor, Đại học St Andrews, tiểu sử Pierre Louis Maupertuis và Alexis Clairaut.*
