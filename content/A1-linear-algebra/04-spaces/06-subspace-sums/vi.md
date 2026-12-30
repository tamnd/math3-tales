---
title: Khi hai thế giới hợp lại
form: 2
quote: "Chúng tôi chỉ đi dã ngoại rồi ăn mấy quả trứng. Thế mà về đến cửa khẩu, người ta bảo chúng tôi đã xuất cảnh."
by: "Sứ giả nước Đông Tây, sau hiệp ước thứ nhất"
---

Vương quốc Đông Tây không có từ nào để chỉ phương bắc, mà cũng chưa bao giờ thấy thiếu.

Cả nước là một con đường thẳng. Dân ở đó là các mũi tên $(x;0)$. Họ cộng với nhau và kéo giãn ra thoải mái mà không bao giờ rời con đường. Cắt ngang qua đó là vương quốc Nam Bắc, nơi ở của các mũi tên $(0;y)$, và dân ở đây tưởng "bên trái" là tên một thứ bệnh. Hai nước chung nhau một ngôi làng, điểm $(0;0)$, nơi hai con đường gặp nhau, và vua nào cũng kê sẵn một cái ghế. Mùa xuân năm nọ, hai vua quyết định nhập hai nước làm một. Trong tập bản đồ của giáo sư Abel, chuyện này chiếm mấy trang liền, vì họ phải ký đến hai hiệp ước.

## Hiệp ước thứ nhất

Hiệp ước thứ nhất rất ngắn. Ai là dân nước này hoặc dân nước kia thì từ nay là dân nước mới. Trong toán học, tập hợp ấy gọi là **hợp** của hai nước. Nếu hai nước là $U$ và $W$ thì hợp viết là $U\cup W$.

Để ăn mừng, người ta tổ chức một buổi dã ngoại. Sứ giả nước Đông Tây đi hai bước về phía đông, sứ giả nước Nam Bắc đi ba bước lên phía bắc, rồi họ cộng hai chuyến đi lại, đúng theo tục lệ của các mũi tên.

$$(2;0)+(0;3)=(2;3)$$

Họ trải khăn ở $(2;3)$ và bày trứng luộc ra. Nhưng $(2;3)$ không nằm trên con đường này, cũng chẳng nằm trên con đường kia. Đó là nước ngoài. Chỉ vì làm một phép cộng mà cả đoàn đã ra khỏi biên giới, và lính gác không cho ai vào lại. Hợp của hai nước không phải là không gian con. Hỏng ở cổng thứ hai, cổng xét tổng.

![Hình 1. Hai con đường và một buổi dã ngoại. Mũi tên của đường này cộng với mũi tên của đường kia ra một điểm không nằm trên đường nào.](figs/01-vi.svg)

Không phải họ chọn nhầm chỗ. Cứ lấy hai không gian con bất kỳ, miễn là không cái nào nằm trọn trong cái kia. Khi đó có một vector $\mathbf u$ thuộc $U$ mà không thuộc $W$, và một vector $\mathbf w$ thuộc $W$ mà không thuộc $U$. Vậy $\mathbf u+\mathbf w$ ở đâu? Nếu tổng ấy ở trong $U$ thì $(\mathbf u+\mathbf w)-\mathbf u=\mathbf w$ cũng phải ở trong $U$, mà $\mathbf w$ thì không. Cùng một lý do, tổng ấy cũng không ở trong $W$. Thế là buổi dã ngoại nào cũng rơi vào nước ngoài. Hợp của hai không gian con chỉ là không gian con khi một bên vốn đã nằm trong bên kia.

## Hiệp ước thứ hai

Hiệp ước thứ hai được viết ngay trên tấm khăn trải dã ngoại. Theo đó, nước mới nhận tất cả những ai là tổng của một vector thuộc $U$ và một vector thuộc $W$. Tập hợp này gọi là **tổng** của hai không gian con.

$$U+W=\{\mathbf u+\mathbf w:\ \mathbf u\in U,\ \mathbf w\in W\}$$

Dấu hai chấm đọc là "trong đó". Bây giờ các cổng đều mở. Hai tổng như thế cộng với nhau theo từng phần, $(\mathbf u+\mathbf w)+(\mathbf u'+\mathbf w')=(\mathbf u+\mathbf u')+(\mathbf w+\mathbf w')$, ngoặc thứ nhất thuộc $U$, ngoặc thứ hai thuộc $W$. Nhân với một số thì cũng nhân từng phần, còn vector $\mathbf 0$ chính là $\mathbf 0+\mathbf 0$. Hai nước cũ đều nằm ở trong, vì $\mathbf u=\mathbf u+\mathbf 0$. Và không có ai được nhận thừa, vì không gian con nào chứa cả hai nước thì buộc phải chứa mọi tổng ấy. Vậy $U+W$ là không gian con nhỏ nhất chứa cả hai. Với hai con đường, đó là cả mặt phẳng, gồm luôn những đồng cỏ ở giữa.

Còn một tập hợp thứ ba, gồm những ai từ trước đã là dân của cả hai nước. Đó là **giao** $U\cap W$. Giao lúc nào cũng là không gian con. Vector-không ở cả hai bên. Hai vector cùng thuộc cả hai bên thì tổng của chúng thuộc $U$, cũng thuộc $W$, và với các bội cũng vậy.

| | Gồm những ai | Với hai con đường | Là không gian con? |
|---|---|---|---|
| $U\cup W$ | ai thuộc bên này hoặc bên kia | hình chữ thập của hai con đường | chỉ khi bên này nằm trong bên kia |
| $U+W$ | ai là một tổng $\mathbf u+\mathbf w$ | cả mặt phẳng | luôn luôn |
| $U\cap W$ | ai thuộc cả hai bên | ngôi làng $(0;0)$ | luôn luôn |

![Hình 2. Hợp, tổng và giao của hai con đường.](figs/02-vi.svg)

Giao không nhất thiết phải bé như vậy. Hãy nhìn vào góc phòng. Sàn nhà là không gian con gồm mọi $(x;y;0)$, bức tường trong cùng là không gian con gồm mọi $(x;0;z)$, với điều kiện cả hai trải ra vô tận và không ai bận tâm đến bàn ghế. Chúng gặp nhau dọc theo chân tường, tức là đường thẳng gồm mọi $(x;0;0)$. Ở trên sàn nghĩa là thỏa mãn phương trình $z=0$. Ở trên tường nghĩa là thỏa mãn phương trình $y=0$. Ở trong giao nghĩa là thỏa mãn cả hai cùng lúc. Vậy hệ phương trình nào có vế phải toàn số $0$ thì tập nghiệm cũng là một giao, mỗi phương trình góp một không gian con. Hai chiếc máy ảnh ở truyện trước cũng vậy. Thứ mà cả hai cùng đánh mất là giao của hai không gian nghiệm, và trong giao ấy chỉ có $\mathbf 0$. Còn tổng của sàn và tường thì là cả không gian, vì $(x;y;z)=(x;y;0)+(0;0;z)$.

![Hình 3. Sàn và tường gặp nhau dọc chân tường. Tổng của chúng là cả căn phòng.](figs/03-vi.svg)

## Người đưa thư

Đã là một nước thì phải có địa chỉ. Người đưa thư mới ghi cho mỗi người dân cách đi đến nhà người ấy, trước hết một vector thuộc $U$, sau đó một vector thuộc $W$. Với $(4;3)$ ông ghi $(4;0)+(0;3)$, và không có cách ghi nào khác. Ông rất hài lòng. Sau đó ông được cử đến đưa thư trong căn phòng.

Nhà ở $(1;2;3)$ lại có hai địa chỉ. Có thể đi trên sàn đến $(1;2;0)$ rồi cộng thêm vector $(0;0;3)$ của tường. Cũng có thể chỉ đi trên sàn đến $(0;2;0)$ rồi cộng thêm vector $(1;0;3)$ của tường. Bước $(1;0;0)$ nằm dọc chân tường nên vừa là của sàn, vừa là của tường, ghi vào nửa nào của phong bì cũng được.

![Hình 4. Hai địa chỉ cho cùng một chỗ. Bước đứt nét (1; 0; 0) dọc chân tường được tính cho sàn ở cách thứ nhất, và cho tường ở cách thứ hai.](figs/04-vi.svg)

::: {.verse}
**Bài ca người đưa thư**

| Nhà ai ở một, hai, ba,
| Thảm dày, tường dựng, tôi qua mỗi ngày.
| Tôi theo sàn đến tận đây,
| Rồi leo ba bước, gõ ngay cửa nhà.
| Em tôi hai bước rẽ ra,
| Phần đường còn lại men qua bức tường.
| Anh em mỗi đứa một đường,
| Gặp nhau trước cửa, biết nhường ai đây?
:::

Mọi rắc rối đều từ phần chung mà ra. Nếu có vector $\mathbf c$ chung cho cả hai không gian con thì lúc nào cũng chuyển được $\mathbf c$ từ nửa này sang nửa kia, $\mathbf u+\mathbf w=(\mathbf u+\mathbf c)+(\mathbf w-\mathbf c)$. Và ngoài ra không còn rắc rối nào khác. Giả sử có người mang hai địa chỉ, $\mathbf u+\mathbf w=\mathbf u'+\mathbf w'$. Khi đó $\mathbf u-\mathbf u'=\mathbf w'-\mathbf w$. Vế trái thuộc $U$, vế phải thuộc $W$, vậy vector này thuộc cả hai. Nếu hai bên chỉ chung nhau $\mathbf 0$ thì $\mathbf u=\mathbf u'$ và $\mathbf w=\mathbf w'$, hóa ra hai địa chỉ chỉ là một.

Nếu trong một tổng, mỗi vector chỉ có một địa chỉ thì tổng ấy gọi là **tổng trực tiếp**, viết là $U\oplus W$, với một vòng tròn quanh dấu cộng. (Ở truyện đầu, dấu cộng có vòng tròn là cách cộng kỳ lạ của hai chiếc cốc. Ở đây dấu ấy đứng giữa hai không gian con và chẳng dính gì đến cốc.) Với hai không gian con, thế tức là chúng chỉ chung nhau vector-không.

Nhưng không nhất thiết phải vuông góc. Cho một con phố chạy theo $(1;0)$ và một con phố nghiêng chạy theo $(1;1)$. Muốn đến $(x;y)$ thì chỉ phố nghiêng mới đưa ta lên cao, nên cần $y$ lần $(1;1)$, rồi $x-y$ lần $(1;0)$. Thế là có đúng một địa chỉ, chẳng hạn $(3;1)=2\,(1;0)+1\,(1;1)$.

![Hình 5. Phố chạy nghiêng, nhưng mỗi chỗ vẫn có đúng một địa chỉ.](figs/05-vi.svg)

Có ba con phố thì phải cẩn thận hơn. Các phố theo $(1;0)$, $(0;1)$ và $(1;1)$, hai phố bất kỳ chỉ gặp nhau ở $\mathbf 0$. Nhưng $(1;1)$ là một chuyến đi trên phố thứ ba, đồng thời cũng là $(1;0)+(0;1)$, một chuyến đi trên hai phố còn lại. Thế là có hai địa chỉ. Với ba không gian con, so sánh từng đôi một là chưa đủ. Mỗi không gian chỉ được chung vector $\mathbf 0$ với *tổng của những không gian còn lại*.

## Hai cái loa

Một cặp loa cũng là một mặt phẳng. Ở mỗi thời điểm, loa trái nhận một số $l$, loa phải nhận một số $r$. Trong mặt phẳng này có một vương quốc mà hai loa nhận như nhau, $(s;s)$, và một vương quốc mà hai loa nhận hai số đối nhau, $(d;-d)$. Hai vương quốc chỉ chung nhau $(0;0)$. Một cặp thuộc cả hai thì vừa là $(s;s)$, vừa là $(d;-d)$, nên $d$ và $-d$ phải là một số, mà chỉ số $0$ mới được như vậy. Gộp lại, chúng cho mọi cặp số, với

$$s=\frac{l+r}{2},\qquad d=\frac{l-r}{2}.$$

Vậy $(5;1)=(3;3)+(2;-2)$, và không có cách tách nào khác. Chiếc đài cũ có một loa thì chỉ cần phần thứ nhất. Phần thứ hai cho biết bên trái và bên phải khác nhau thế nào. Khi đã chắc chắn chỉ có một cách tách, ta có thể gửi riêng hai phần, xử lý riêng từng phần, rồi cuối cùng ghép lại mà không mất gì.

![Hình 6. Cặp số cho hai loa, tách thành phần giống nhau và phần đối nhau.](figs/06-vi.svg)

| Hai không gian con | Phần chung | Tổng | Số địa chỉ |
|---|---|---|---|
| hai con đường | $(0;0)$ | mặt phẳng | một |
| sàn và tường | đường thẳng gồm mọi $(x;0;0)$ | cả không gian | vô số |
| phố thẳng và phố nghiêng | $(0;0)$ | mặt phẳng | một |
| giống nhau và đối nhau | $(0;0)$ | mọi cặp $(l;r)$ | một |

## Con đường đã đi

![Hình 7. Từ hai con đường đến một địa chỉ.](figs/07-vi.svg)

Hai vua ký hiệp ước thứ hai, và nước ấy còn đến bây giờ. Hôm nay nếu có ai hỏi người đưa thư thế nào là một hiệp ước tốt, ông đáp rằng thư tới được nhà nào thì nhà ấy phải là dân trong nước, và tới mỗi nhà chỉ nên có một lối.

Ngôi nhà cuối cùng trên đường đi của ông có một chiếc hộp bốn công tắc ở hành lang. Mỗi công tắc chỉ có bật hoặc tắt, không có gì ở giữa. Ông nghĩ có thể cộng hai cách đặt công tắc với nhau, như cộng hai chuyến đi. Nhưng nhân một cách đặt với một nửa, hay với $\sqrt2$, thì biết làm thế nào? Những con số dùng để nhân có nhất thiết phải là số thực không?

## Bí mật toán học

> **Định nghĩa.** Cho $U$ và $W$ là hai không gian con của không gian vector $V$. **Tổng** của chúng là $U+W=\{\mathbf u+\mathbf w:\ \mathbf u\in U,\ \mathbf w\in W\}$, còn **giao** $U\cap W$ là tập hợp mọi vector thuộc cả hai. Tổng ấy là **tổng trực tiếp**, viết là $U\oplus W$, nếu mỗi vector của nó chỉ có một cách viết thành $\mathbf u+\mathbf w$.
>
> **Định lý.** $U\cap W$ và $U+W$ là các không gian con của $V$. Không gian con nào chứa cả $U$ và $W$ thì chứa $U+W$. Hợp $U\cup W$ là không gian con khi và chỉ khi một trong hai nằm trong không gian con còn lại.
>
> **Định lý.** Tổng $U+W$ là tổng trực tiếp khi và chỉ khi $U\cap W=\{\mathbf 0\}$.

Cách đọc ký hiệu: $\cup$ giống cái bát hứng lấy cả hai, còn $\cap$ chỉ giữ phần chung. $U\oplus W$ vẫn là tập hợp $U+W$, vòng tròn chỉ thêm một lời hứa về địa chỉ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hợp | Buổi dã ngoại ở nước ngoài, tại $(2;3)$ | Thấy rằng gom hai tập hợp lại là chưa đủ |
| Tổng | Hiệp ước thứ hai, có cả đồng cỏ | Tìm không gian con nhỏ nhất chứa cả hai |
| Giao | Chân tường | Thỏa mãn nhiều phương trình cùng lúc |
| Tổng trực tiếp | Một lá thư, một lối đi | Tách một vector mà chắc chắn về từng phần |
| Ba con phố | $(1;1)$ đi thẳng, hoặc $(1;0)+(0;1)$ | So mỗi phần với tổng những phần còn lại |
| Giống nhau và đối nhau | Hai cái loa | Xử lý riêng phần chung và phần khác biệt |

## Thử nghĩ xem

1. Trong không gian, cho $U$ gồm mọi vector có $x+y+z=0$ và $W$ gồm mọi vector có $x=y$. Tìm $U\cap W$.
2. Đường chéo chính của ma trận $2\times2$ đi từ góc trên bên trái xuống góc dưới bên phải. Ma trận đối xứng có hai số bằng nhau ở hai góc còn lại. Ma trận phản đối xứng có hai số đối nhau ở hai góc ấy, và đường chéo chính toàn số $0$. Hãy tách $\begin{pmatrix}1&4\\2&3\end{pmatrix}$ thành một phần đối xứng và một phần phản đối xứng. Có cách thứ hai không?
3. $U+U$ có lớn gấp đôi $U$ không?

::: {.answers}
**Lời giải.** 1. $x=y$ và $z=-2x$, nên đó là đường thẳng gồm mọi $t(1;1;-2)$. Trong không gian, hai mặt phẳng qua gốc bao giờ cũng chung nhau ít nhất một đường thẳng. 2. $\begin{pmatrix}1&3\\3&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Đây chính là cách tách của hai cái loa, với $4$ và $2$ là loa trái và loa phải. Không có cách thứ hai, vì ma trận vừa đối xứng vừa phản đối xứng thì toàn số $0$. 3. Không, $U+U=U$. Tổng của hai vector thuộc $U$ vốn đã thuộc $U$.
:::

## Ghi chú lịch sử

**Nửa tổng và nửa hiệu.** Tháng 12 năm 1931, Alan Blumlein nộp đơn xin một bằng sáng chế ở Anh về cách truyền, ghi và phát âm thanh sao cho người nghe nhận ra phương hướng. Bằng được công bố tháng 6 năm 1933. Một trong các mạch điện trong đó nhận dòng điện từ hai micrô. Một nhánh cho ra nửa tổng của hai đầu vào, nhánh kia cho ra nửa hiệu. Đó chính là $s$ và $d$ ở Hình 6. Bằng sáng chế còn mô tả cách khắc hai kênh như thế vào cùng một rãnh đĩa. Khi ấy kim chạy lên xuống cho kênh này và sang hai bên cho kênh kia, và hai phương ấy lại là hai đường thẳng chỉ chung nhau vector-không.

*Nguồn: Bằng sáng chế Anh số 394.325, "Improvements in and relating to sound-transmission, sound-recording and sound-reproducing systems", nộp đơn ngày 14 tháng 12 năm 1931, trên Google Patents.*
