---
title: Chiếc vòng trên quả cầu
form: 2
quote: "Tôi chỉ đi có một vòng tròn, mà hai người cầm sổ ghi chép toát cả mồ hôi."
by: "Con ruồi, trên chiếc vòng treo rèm"
---

Cái vòng bám được vào quả địa cầu là nhờ mật ong.

Mật ong dính ở đó từ bữa sáng, lúc Oliver vừa cầm bánh mì vừa tìm đường xích đạo. Nhờ vậy cái vòng đồng của tấm rèm nằm yên ở chỗ nó rơi xuống, nghiêng nghiêng trên quả cầu nhỏ, chạm vào quả cầu suốt một vòng. Chẳng mấy chốc một con ruồi tìm đến chỗ mật ong và bắt đầu bò dọc theo vòng đồng. Cô Sevlumma, người vẽ bản đồ, liền bày ra một trò chơi. Cô bé Alice ngồi quay lưng lại bàn và phải nói con ruồi đang ở đâu. Oliver chỉ được đọc to một trong ba con số của nó.

"Đông $1$," Oliver đọc. "Thế thì bắc $2$, cao $1$," Alice nói ngay với bức tường. "Sai rồi," Oliver bảo. "Bắc $1$, cao $2$. Nhưng nếu là một phút trước thì cậu nói đúng."

Một con số cho ta biết được bao nhiêu về một chỗ trên vòng, và trong ba số thì đọc số nào cũng như nhau chăng?

## Hai điều kiện cho một con ruồi

Ta đo từ tâm quả địa cầu, lấy bề ngang ngón tay cái làm đơn vị: $x$ ngón về đông, $y$ ngón về bắc, $z$ ngón lên cao. Theo định lý Pythagoras, $x^2+y^2+z^2$ là bình phương khoảng cách đến tâm. Quả cầu có bán kính khoảng $2{,}45$ ngón, và bình phương của số ấy là $6$. Cái vòng nằm trong một mặt phẳng cắt mỗi trục trong ba trục tại $4$. Trên mặt phẳng này, ba con số luôn có tổng bằng $4$. Vậy con ruồi phải theo hai điều kiện:

$$x^2+y^2+z^2=6,\qquad x+y+z=4.$$

![Hình 1. Bên trái: quả cầu và cái vòng, con ruồi ở chỗ (1; 2; 1). Bên phải: cũng cảnh ấy nhìn từ trên xuống. Từ đây cái vòng trông dẹt đi, và độ cao của mỗi chỗ là z = 4 − x − y.](figs/01-vi.svg)

Chỗ $(1;\ 2;\ 1)$ thỏa mãn cả hai, vì $1+4+1=6$ và $1+2+1=4$. Chỗ $(1;\ 1;\ 2)$ cũng thỏa mãn, mà lại có cùng tọa độ đông. Oliver và Alice đều nói về những chỗ có thật trên vòng.

"Có ba số, mỗi điều kiện tiêu mất một số," Oliver nói. "Còn lại một. Tớ đọc số nào mà chẳng được." Đếm như thế là khéo. Ta sẽ thử xem ở một chỗ, nơi con ruồi vừa dừng lại chùi chân: chỗ $(1;\ 2;\ 1)$.

## Một số dẫn đường

Giống như với đường mức $1400$ mét ở truyện trước, ta đặt một cái khung nhỏ quanh chỗ ấy. Chỗ $(1;\ 1;\ 2)$ nằm ngoài khung. Bây giờ Oliver đọc những số gần với số của con ruồi, còn ta tìm trong khung những chỗ trên vòng ứng với chúng:

| Oliver đọc | Những chỗ gần con ruồi |
|---|---|
| đông $0{,}9$ | $(0{,}9;\ 1{,}989;\ 1{,}111)$ |
| đông $1{,}1$ | $(1{,}1;\ 1{,}991;\ 0{,}909)$ |
| bắc $1{,}9$ | $(0{,}746;\ 1{,}9;\ 1{,}354)$ và $(1{,}354;\ 1{,}9;\ 0{,}746)$ |
| bắc $2{,}1$ | không có chỗ nào |

Alice tìm ra mỗi hàng như vậy bằng kiến thức ở trường. Với đông $1{,}1$, hai số kia phải có tổng $2{,}9$ và tổng bình phương $6-1{,}21=4{,}79$. Khi ấy tích của chúng là $\frac12(2{,}9^2-4{,}79)=1{,}81$, nên chúng là hai nghiệm của $t^2-2{,}9\,t+1{,}81=0$. Đó là $1{,}991$ và $0{,}909$.

![Hình 2. Cái khung quanh con ruồi, nhìn từ trên xuống. Trong khung, đường đông 1,1 gặp vòng một lần. Đường bắc 1,9 gặp vòng hai lần, còn đường bắc 2,1 không gặp lần nào.](figs/02-vi.svg)

Ta gọi con số được đọc lên là **số dẫn đường**. Nó đi trước, hai số kia phải theo sau. (Sách toán gọi nó là biến tự do.) Gần con ruồi này, tọa độ đông dẫn đường tốt. Tọa độ bắc thì dẫn dở, vì $2$ đã là giá trị lớn nhất của nó trên cả vòng.

Vì sao nó không vượt quá $2$? Nếu hai số có tổng $a$ thì tổng bình phương của chúng ít nhất là $\frac{a^2}2$, và nhỏ nhất khi hai số bằng nhau. Với bắc $2{,}1$, tọa độ đông và độ cao phải có tổng $1{,}9$, nên tổng bình phương ít nhất là $1{,}805$. Nhưng chỉ còn lại $6-4{,}41=1{,}59$. Còn ngay dưới $2$ thì có hai chỗ, và chỉ nghe tọa độ bắc thì không biết là chỗ nào.

Vậy Oliver đếm đúng, có một số được tự do, nhưng không phải số nào cũng được. Có cách nào nhận ra số ấy trước, khỏi phải tính từng chỗ không?

## Hai điều kiện cho một bước nhỏ

Con ruồi bước một bước nhỏ: $s$ về đông, $k$ về bắc, $l$ lên cao. Nó phải ở lại trên vòng, nên cả hai tổng đều không được thay đổi. Chúng thay đổi nhanh hay chậm là do độ dốc. Bình phương $x^2$ có độ dốc $2x$, nên tại $(1;\ 2;\ 1)$ tổng thứ nhất thay đổi khoảng $2s+4k+2l$, tổng thứ hai thay đổi $s+k+l$. Xếp vào bảng, mỗi hàng một điều kiện, mỗi cột một con số:

$$\begin{pmatrix}2&4&2\\1&1&1\end{pmatrix}.$$

Để tọa độ đông dẫn đường với $s=0{,}1$. Khi ấy hai bước kia phải thỏa mãn

$$4k+2l=-0{,}2,\qquad k+l=-0{,}1.$$

Lấy phương trình đầu trừ đi hai lần phương trình sau thì còn $2k=0$. Vậy $k=0$ và $l=-0{,}1$. Ta đoán ra chỗ $(1{,}1;\ 2;\ 0{,}9)$, còn chỗ đúng có trong bảng ở trên, $(1{,}1;\ 1{,}991;\ 0{,}909)$. Mỗi số sai chưa đến một phần trăm ngón tay.

Giờ để tọa độ bắc dẫn đường với $k=0{,}1$. Điều kiện thứ nhất đòi $2s+2l=-0{,}4$, tức là $s+l=-0{,}2$. Điều kiện thứ hai đòi $s+l=-0{,}1$. Một tổng mà phải bằng hai số khác nhau. Không bước nào làm được.

![Hình 3. Mỗi điều kiện cho hai bước đi theo là một đường thẳng, và bước thỏa mãn cả hai là điểm chung. Khi tọa độ đông dẫn đường, hai đường thẳng gặp nhau một lần. Khi tọa độ bắc dẫn đường, chúng song song.](figs/03-vi.svg)

Hai đường thẳng gặp nhau tại đúng một điểm nếu định thức lập từ hai cột của chúng khác $0$. Vậy cứ lấy ngón tay cái che cột của số dẫn đường đi, rồi tính với phần còn lại:

| Số dẫn đường | Hai cột còn lại | Định thức | Quanh con ruồi |
|---|---|---|---|
| đông | $(4;\ 1)$ và $(2;\ 1)$ | $2$ | bắc và cao đi theo |
| bắc | $(2;\ 1)$ và $(2;\ 1)$ | $0$ | không hứa gì |
| cao | $(2;\ 1)$ và $(4;\ 1)$ | $-2$ | đông và bắc đi theo |

Đứng sau chuyện này vẫn là định lý của truyện trước, **định lý hàm ẩn**, lần này cho nhiều điều kiện cùng lúc. Ở truyện trước, một độ dốc phải khác $0$. Ở đây, định thức của các cột không thuộc về số dẫn đường phải khác $0$.

## Ba số đọc cho biết chỗ

Bảng trên tính như thể quanh con ruồi mọi thứ đều thẳng. Vì sao tin được nó cho một cái vòng cong? Lúc này Alice đã quay mặt lại. Với mỗi chỗ gần con ruồi, kể cả những chỗ không nằm trên vòng, cô ghi ba số đọc cạnh nhau:

$$(x;\,y;\,z)\ \mapsto\ (x;\ \ x^2+y^2+z^2;\ \ x+y+z).$$

Đứng đầu là số dẫn đường, giữ nguyên, sau nó là hai tổng. Con ruồi có ba số đọc $(1;\ 6;\ 4)$. Đây là một ánh xạ từ ba số sang ba số, và ở truyện thứ ba của chương này ta đã hỏi khi nào thì quay về được. Quanh một chỗ thì quay về được, nếu bảng độ dốc tại đó có định thức khác $0$. Ở đây định thức là

$$\det\begin{pmatrix}1&0&0\\2&4&2\\1&1&1\end{pmatrix}=\det\begin{pmatrix}4&2\\1&1\end{pmatrix}=2.$$

Hàng $1,0,0$ chỉ để lại cái khối nhỏ, đúng cái khối còn thấy bên cạnh ngón tay cái. Vậy quanh con ruồi, mỗi bộ ba số đọc gần $(1;\ 6;\ 4)$ ứng với đúng một chỗ. Và ai đọc "đông $1{,}1$" thì thật ra đã cho đủ ba số đọc, $(1{,}1;\ 6;\ 4)$, vì hai số sau ở đâu trên vòng cũng như nhau.

![Hình 4. Ba số đọc của Alice. Từ một chỗ sang ba số đọc rồi quay về. Trên vòng, hai số đọc sau không bao giờ đổi, nên chỉ cần số đầu.](figs/04-vi.svg)

## Đi hết một vòng

Có phải chỗ nào trên vòng cũng có số dẫn đường không? Cột bắc và cột cao có định thức $2y-2z$. Vậy tọa độ đông chỉ chịu thua ở nơi $y=z$, tọa độ bắc ở nơi $x=z$, độ cao ở nơi $x=y$. Nếu hai số cùng chịu thua tại một chỗ thì cả ba số bằng nhau, mỗi số là $\frac43$, và tổng bình phương là $\frac{16}3$ chứ không phải $6$. Bởi thế tại mỗi chỗ trên vòng, ít nhất hai trong ba số dẫn đường được.

![Hình 5. Cái vòng nhìn từ phía trước. Ở sáu chỗ, một trong ba số không dẫn đường được, và ở đó nó đang lớn nhất hoặc nhỏ nhất.](figs/05-vi.svg)

Đi hết một vòng, con ruồi cần nhiều hơn một số dẫn đường, cũng như ta từng cần bốn bảng kê cho cái vòng quanh núi.

## Cái pít-tông không biết đường

Trong máy móc cũng thế, có bộ phận dẫn và có bộ phận theo. Oliver nghĩ đến chiếc đầu máy hơi nước ở nhà ga cuối tuyến dưới kia. Pít-tông của nó chạy tới chạy lui và làm quay bánh xe nhờ một thanh truyền. Chốt trên bánh xe ở chỗ $(x;\ y)$ tính từ trục bánh, với đơn vị là khoảng cách từ trục đến chốt. Thanh truyền dài $3$, đầu kia của nó được pít-tông đẩy dọc theo đường $y=0$, tại vị trí $w$. Ba số, hai điều kiện:

$$x^2+y^2=1,\qquad (w-x)^2+y^2=9.$$

Có một số được tự do. Để $w$ tự do, tức là để pít-tông dẫn bánh xe, được không? Hai cột của $x$ và $y$ khi ấy là

$$\begin{pmatrix}2x&2y\\-2(w-x)&2y\end{pmatrix},\qquad\text{định thức }4yw.$$

Nó bằng $0$ đúng khi $y=0$, vì $w$ luôn nằm giữa $2$ và $4$. Lúc ấy chốt, trục và thanh truyền nằm trên một đường thẳng. Pít-tông đã đi hết hành trình, còn bánh xe thì quay tiếp lên trên hay xuống dưới đều được. Các kỹ sư gọi đó là điểm chết.

![Hình 6. Ở trên, chốt đang ở chỗ cao nhất, vị trí của pít-tông quyết định bánh xe nhích thế nào. Ở dưới, tại điểm chết, pít-tông lùi cùng một đoạn mà bánh xe có hai cách quay.](figs/06-vi.svg)

Đầu máy nào dừng đúng lúc ấy thì không thể khởi động bằng cái pít-tông này. Vì thế nó có cái thứ hai ở bên kia, với chốt đặt lệch một phần tư vòng. Khi cái thứ nhất ở điểm chết thì cái thứ hai dẫn.

## Đếm thôi chưa đủ

Với $n$ số và $m$ điều kiện, ta chờ đợi $n-m$ số tự do. Nếu mọi điều kiện đều thẳng, không có bình phương, không có tích, ta tính được các số đi theo bằng những quy tắc của Tập A1. Nhưng ngay ở đó, đếm cũng có thể đánh lừa ta. Hai điều kiện $x+y+z=4$ và $2x+2y+2z=8$ trên giấy là hai, mà chỉ nói một điều. Chúng để lại cả một mặt phẳng, và có tới hai số tự do.

Với điều kiện cong thì chuyện ngược lại cũng có thể xảy ra. Hãy thu nhỏ quả cầu đến khi bình phương bán kính còn $\frac{16}3$. Khi ấy nó chỉ vừa chạm mặt phẳng, tại chỗ $\left(\frac43;\ \frac43;\ \frac43\right)$. Ba số bớt đi hai điều kiện thì phải còn một số tự do. Ở đây đếm như thế là sai, vì chẳng còn số nào để chọn.

![Hình 7. Quả cầu và mặt phẳng nhìn từ bên cạnh. Chúng gặp nhau theo một cái vòng, tại một điểm, hoặc không gặp nhau.](figs/07-vi.svg)

Cái bảng nhận ra điều đó. Tại chỗ ấy, hàng thứ nhất có ba lần $\frac83$, hàng thứ hai có ba lần $1$, và che cột nào đi thì định thức cũng bằng $0$. Ở đó không số nào dẫn đường được.

## Con đường đã đi

![Hình 8. Che cột của số dẫn đường rồi nhìn phần còn lại. Cùng ba cột ấy, ba câu hỏi khác nhau.](figs/08-vi.svg)

::: {.verse}
**Ai dẫn đường?**

| Ba con số dắt tay nhau
| Đi quanh vòng nhỏ, trước sau một hàng.
| Đông đi trước, dẫn đường sang,
| Bắc và cao bước nhịp nhàng theo sau.
|
| Lên cao nhất, bắc quay đầu,
| Hỏi rằng trái, phải, về đâu: chịu thua.
| Đông đành dẫn tiếp như xưa,
| Bắc, cao lại bước cho vừa nhịp đi.
:::

Họ chơi cho đến khi hết mật ong. Con ruồi bèn bay sang tấm bản đồ treo tường và dạo bước dọc theo đường mức $1200$ mét, nhanh nhẹn, chẳng cần ai dẫn. Đến cái đèo thì nó dừng lại. Ở đó đường mức tự cắt mình: trước mặt con ruồi có ba lối, sau lưng là lối thứ tư. Trên vòng đồng nó chưa gặp chuyện như thế bao giờ. Một chỗ phải có điều gì thì mới chỉ có một đường đi qua nó?

## Bí mật toán học

> **Định lý hàm ẩn:** cho $F$ là ánh xạ thuộc lớp $C^1$ từ một tập mở của $\mathbb R^n$ vào $\mathbb R^m$, với $m < n$. Viết $n$ số thành $(u,w)$, trong đó $u$ gồm $n-m$ số và $w$ gồm $m$ số. Giả sử $F(b,d)=c$, và ma trận Jacobi tại $(b,d)$ gồm khối $A$ (các cột của $u$) và khối $B$ (các cột của $w$). Nếu $\det B\ne0$ thì có một tập mở $V$ quanh $b$, một tập mở $W$ quanh $(b,d)$ và một ánh xạ $\varphi$ thuộc lớp $C^1$ từ $V$ vào $\mathbb R^m$, sao cho các nghiệm của $F=c$ trong $W$ đúng là các chỗ $(u,\varphi(u))$ với $u$ thuộc $V$.
>
> **Các độ dốc của nó:** ma trận Jacobi của $\varphi$ tại $b$ là $-B^{-1}A$.
>
> **Trường hợp tuyến tính:** nếu $F(u,w)=Au+Bw$ và $\det B\ne0$ thì $w=B^{-1}(c-Au)$ ở khắp nơi.

Các số trong $u$ là những số dẫn đường, gọi là biến tự do, còn các số trong $w$ đi theo. Với con ruồi và tọa độ đông dẫn đường, $u=x$ và $w=(y,z)$, khối $A$ là cột $(2;\ 1)$, và

$$-B^{-1}A=-\frac12\begin{pmatrix}1&-2\\-1&4\end{pmatrix}\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}0\\-1\end{pmatrix}.$$

Đó chính là $k=0$ và $l=-0{,}1$, tính cho trọn một ngón thay vì một phần mười. Cách chứng minh là cách của Alice với ba số đọc: theo định lý hàm ngược, ánh xạ $(u,w)\mapsto(u,F(u,w))$ có ánh xạ ngược ở quanh chỗ đang xét, và ta đặt $c$ vào các vị trí cuối của nó. Công thức độ dốc suy ra từ quy tắc đạo hàm của hàm hợp, vì $F(u,\varphi(u))=c$ không thay đổi, nên $A+B\,D\varphi=0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số dẫn đường | Con ruồi trên vòng | Tả một vật cong bằng một con số |
| Che một cột, $\det B\ne0$ | Ngón tay cái trên bảng | Biết ở đây số nào dẫn đường được |
| $\det B=0$ | Điểm chết của pít-tông | Biết lúc nào phải tìm số dẫn đường khác |
| Số dẫn đường viết trước các điều kiện | Ba số đọc cho biết chỗ | Suy ra định lý từ đường về |
| $n-m$ số tự do | Quả cầu chỉ vừa chạm | Đếm, rồi nhớ kiểm tra lại cái bảng |

## Thử nghĩ xem

1. Chỗ $(2;\ 1;\ 1)$ cũng nằm trên vòng. Ở đó số nào trong ba số dẫn đường được? Cho tọa độ bắc tăng $0{,}1$ rồi đoán hai số kia.
2. Gần gốc tọa độ, $xyz+\sin(x+y+z)=0$ là một điều kiện cho ba số. Ở đó $z$ có đi theo hai số kia được không? Nếu $x$ tăng $0{,}1$ thì $z$ thay đổi bao nhiêu?
3. Bốn số thỏa mãn $x^2-y^2+uv=1$ và $2xy+u-v=0$. Tại $(x;\,y;\,u;\,v)=(1;\,0;\,0;\,0)$, bảng có hai hàng $2,0,0,0$ và $0,2,1,-1$. Cặp số nào đi theo cặp còn lại được?

::: {.answers}
**Lời giải.** 1. Bảng có hai hàng $4,2,2$ và $1,1,1$. Che cột đông thì còn hai cột bằng nhau, nên tọa độ đông không dẫn đường được. Tọa độ bắc và độ cao thì được. Khi tọa độ bắc tăng $0{,}1$, tọa độ đông vẫn gần $2$, còn độ cao giảm xuống khoảng $0{,}9$. 2. Các độ dốc tại gốc là $1$, $1$, $1$. Độ dốc theo $z$ khác $0$, nên $z$ đi theo được, và nó giảm khoảng $0{,}1$. 3. Ở hàng đầu chỉ $x$ có số khác $0$, nên $x$ phải thuộc cặp đi theo. Các cặp $x$ và $y$, $x$ và $u$, $x$ và $v$ có định thức $4$, $2$ và $-2$, cặp nào cũng đi theo được. Mọi cặp không có $x$ đều có định thức $0$.
:::

## Ghi chú lịch sử

**Hai bánh xe và một thanh nối.** James Watt, kỹ sư người Scotland nổi tiếng với máy hơi nước, sống từ 1736 đến 1819, và có một đường cong mang tên ông. Lấy hai bánh xe bằng nhau rồi gắn hai đầu một thanh cứng vào hai vành bánh. Mỗi đầu thanh cần hai số, cộng lại là bốn. Có ba điều kiện: mỗi vành bánh một điều kiện, và chiều dài của thanh là điều kiện thứ ba. Còn lại một số, và khi hai bánh quay, điểm giữa của thanh vẽ ra đường cong Watt. Vào những năm 1870, Sylvester, Kempe và Cayley nghiên cứu những cơ cấu thanh nối như vậy. Kempe chứng minh rằng mọi mẩu hữu hạn của một đường cong đại số, tức là đường cong cho bởi một phương trình đa thức, đều vẽ được bằng một cơ cấu như thế: các thanh và khớp nối, với một số còn tự do.

*Nguồn: "Watt's Curve", Famous Curves Index, MacTutor.*
