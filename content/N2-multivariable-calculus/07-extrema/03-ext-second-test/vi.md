---
title: Cái mũ, cái bát và cái yên
form: 2
quote: "Tôi đã bắt tay đỉnh núi. Nó đội mũ, và không chịu ngả mũ chào."
by: "Một người khách vừa từ sương mù bước vào"
---

Giữa sương mù, biển chỉ đường chỉ là một cái cọc giữ kín ý kiến của mình. Muốn đọc thì phải dí mũi vào biển, mà thường thì trán đã đụng cọc từ trước đó rồi.

Vì thế bác giữ nhà gỗ quyết định rằng ngọn núi phải đọc được bằng tay. Bốn nơi tấm ván nằm ngang, bác dựng mỗi nơi một cây cọc, rồi đẽo bốn miếng gỗ để gắn lên đầu cọc: một cái mũ, một cái bát và hai cái yên. Ai gặp cọc trong sương chỉ cần đưa tay lên sờ. Gặp cái mũ thì biết từ đây lối nào cũng xuống, gặp cái bát thì biết lối nào cũng lên, còn gặp cái yên thì có hai lối lên và hai lối xuống.

Nhưng trước khi cầm búa, bác muốn nghe một lý do. Trong bảng của cô bé Alice, mỗi nơi chỉ được so với bốn chỗ bên cạnh, mà từ tối canh đổ bác không tin vào bốn hướng nữa. "Bác chỉ đóng đinh một lần thôi," bác nói.

![Hình 1. Bốn nơi ván nằm ngang và ba hình dạng. Miếng gỗ nào hợp với cọc nào?](figs/01-vi.svg)

## Mặt đất cong nhiều hay ít

Alice lấy lại bảng số của truyện thứ nhất. Lần này cô chỉ ghi độ cao thay đổi bao nhiêu mét khi đi khỏi cọc $100$ mét.

| Cọc | Đông | Tây | Bắc | Nam |
|---|---:|---:|---:|---:|
| $(1;\ 1)$ | −3,1 | −2,9 | −3,1 | −2,9 |
| $(-1;\ -1)$ | 2,9 | 3,1 | 2,9 | 3,1 |
| $(1;\ -1)$ | −3,1 | −2,9 | 2,9 | 3,1 |
| $(-1;\ 1)$ | 2,9 | 3,1 | −3,1 | −2,9 |

Hãy nhìn dòng đầu và đi ngang qua cây cọc ấy từ tây sang đông. Trên $0{,}1$ kilômét trước cọc, đất lên $2{,}9$ mét, vậy độ dốc vào khoảng $29$ mét trên mỗi kilômét. Trên $0{,}1$ kilômét sau cọc, đất xuống $3{,}1$ mét, độ dốc vào khoảng $-31$. Độ dốc thứ nhất ứng với điểm giữa của đoạn trước, cách cọc $0{,}05$ kilômét, còn độ dốc thứ hai ứng với điểm giữa của đoạn sau, cũng cách cọc $0{,}05$ kilômét. Vậy trên $0{,}1$ kilômét độ dốc thay đổi $-60$. Tính cho cả kilômét thì được $-600$.

Con số này cho biết độ dốc thay đổi nhanh đến đâu. Nó chính là đạo hàm cấp hai của Chương 6, và ở đây ta gọi là **độ cong**. (Trong sách, "độ cong" còn là tên của một đại lượng khác, đo xem một đường uốn gắt đến đâu. Trong chương này, chữ ấy luôn chỉ đạo hàm cấp hai.) Độ cong âm nghĩa là đất khum lên dưới chân như mu bàn tay, độ cong dương nghĩa là đất trũng xuống như lòng bàn tay. Độ dốc của ngọn núi là $300(1-x^2)$ về phía đông và $300(1-y^2)$ về phía bắc. Từ đó tính được đúng độ cong tại mỗi điểm $(x;\ y)$: theo hướng đông là $-600x$, theo hướng bắc là $-600y$.

Còn một độ cong thứ ba, gọi là độ cong hỗn hợp. Nó cho biết khi ta đi về bắc thì độ dốc về phía đông thay đổi nhanh đến đâu. Trên ngọn núi này nó bằng $0$ ở mọi nơi, vì trong $300(1-x^2)$ không có $y$. Ta viết $a$ cho độ cong theo hướng đông, $b$ cho độ cong hỗn hợp và $c$ cho độ cong theo hướng bắc.

| Cọc | $a$ | $b$ | $c$ | $ac-b^2$ |
|---|---:|---:|---:|---:|
| $(1;\ 1)$ | −600 | 0 | −600 | 360000 |
| $(-1;\ -1)$ | 600 | 0 | 600 | 360000 |
| $(1;\ -1)$ | −600 | 0 | 600 | −360000 |
| $(-1;\ 1)$ | 600 | 0 | −600 | −360000 |

Cột cuối là con số đã giúp ta phân loại bát canh ở truyện trước. Nhưng $a$, $b$, $c$ bây giờ mang nghĩa mới. Ở đó chúng nằm trong công thức $ax^2+2bxy+cy^2$ của cái bát, còn ở đây chúng là độ cong. Độ cong của cái bát lớn gấp đôi: $x^2$ có độ dốc $2x$ và độ cong $2$. Cả ba số đều gấp đôi, nên $ac-b^2$ lớn gấp $4$ lần và vẫn giữ dấu.

Trên ngọn núi, nối hai bên với nhau là tấm ván cong của Chương 6. Gần một nơi ván nằm ngang, khi bước $u$ về đông và $v$ về bắc, tấm ván cong có độ cao

$$\text{độ cao tại cọc}+\tfrac12\bigl(au^2+2buv+cv^2\bigr).$$

Số $\frac12$ ở đây trả lại đúng phần đã gấp đôi. Vậy tấm ván cong là cái mũ tại $(1;\ 1)$, là cái bát tại $(-1;\ -1)$ và là cái yên tại hai nơi còn lại. Lần này câu trả lời đúng cho mọi hướng.

![Hình 2. Mặt đất trong vòng nửa kilômét quanh ba cây cọc, trong không gian và trên bản đồ tròn. Dấu trừ là chỗ thấp hơn chân cọc, dấu cộng là chỗ cao hơn.](figs/02-vi.svg)

## Bình phương và lập phương

"Ván là ván," bác giữ nhà gỗ nói. "Còn cọc của bác thì cắm xuống đất." Bác có lý. Tấm ván cong chỉ đi sát mặt đất, và giữa hai thứ vẫn có sai số. Liệu ở đâu đó sai số có đẩy phồng mặt đất lên, đến mức cái mũ chẳng còn là mũ nữa?

Với ngọn núi này, ta xem được tận mặt sai số ấy. Cách đỉnh một khoảng $u$ về phía đông, ta thay $1+u$ vào $p(t)=3t-t^3$:

$$3(1+u)-(1+3u+3u^2+u^3)=2-3u^2-u^3.$$

Đi $v$ về phía bắc thì cũng thế. Gọi $r$ là khoảng cách đến cọc, tức là $r^2=u^2+v^2$. Khi đó độ cao là

$$h(1+u,1+v)=1600-300r^2-100(u^3+v^3).$$

Hai phần đầu là cái mũ. Phần cuối là sai số. Nó đẩy mặt đất lên ở những chỗ $u^3+v^3$ âm, chẳng hạn về phía nam và phía tây. Nó đẩy được mạnh đến đâu? Cả $u$ lẫn $v$ đều không dài hơn $r$, nên độ lớn của $u^3+v^3$, không kể dấu, nhiều nhất là $r\cdot u^2+r\cdot v^2=r^3$. Vậy sai số không nâng được mặt đất quá $100r^3$.

| Khoảng cách $r$ (km) | 0,1 | 0,5 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|
| Cái mũ hạ xuống $300r^2$ | 3 | 75 | 300 | 1200 | 2700 |
| Sai số nâng lên nhiều nhất $100r^3$ | 0,1 | 12,5 | 100 | 800 | 2700 |

Ở gần cọc, lập phương không có cửa thắng. Khoảng cách giảm một nửa thì bình phương chia cho $4$, còn lập phương chia cho $8$. Càng đến gần, cái mũ càng thắng đậm, và phải ra đến $3$ kilômét thì sai số mới đuổi kịp. Ở đó nó đuổi kịp thật: nơi $(1;\ -2)$ trên mép bản đồ cách đỉnh $3$ kilômét về phía nam và cũng cao $1600$ mét.

![Hình 3. Độ cao quanh cây cọc (1; 1). Đường màu cam chỉ tính cái mũ. Mặt đất có thể nằm ở bất cứ đâu trong dải xanh, và khi chưa đi đủ 3 kilômét thì cả dải nằm dưới số 0.](figs/03-vi.svg)

Ở ngọn núi khác, con số khác nhưng lý do vẫn vậy. Theo hướng nào cái mũ cũng hạ xuống ít nhất $mr^2$, với một số cố định $m>0$. Truyện trước đã tìm ra một số $m$ như thế: đó là điểm thấp nhất của một đường cong. Còn sai số thì, như Chương 6 đã chỉ ra cho các hàm có đạo hàm cấp hai liên tục, trở nên rất nhỏ ngay cả khi đem so với $r^2$. Vậy đứng đủ gần cọc thì sai số nhỏ hơn $\frac12mr^2$. Ở đó cái mũ lấy đi ít nhất $mr^2$, sai số chỉ trả lại chưa đến một nửa, nên mặt đất vẫn thấp hơn chân cọc. Với cái bát thì lật ngược hình lại.

Với cái yên, chỉ cần hai hướng. Tại $(1;\ -1)$, tấm ván cong hạ xuống $300u^2$ theo hướng đông và lên cao $300v^2$ theo hướng bắc. Theo từng hướng ấy, sai số lại thua bình phương như trên. Vậy sát bên cọc có chỗ thấp hơn và cũng có chỗ cao hơn, nên nơi này không phải đỉnh, cũng không phải chỗ trũng.

::: {.verse}
**Bốn cây cọc trong sương**

| Sương dày thì cứ đưa tay,
| Gỗ trên đầu cọc sẽ bày lối đi.
| Mũ tròn: còn phải leo chi,
| Quanh đây thấp cả, trên thì toàn mây.
| Bát tròn: bốn phía dốc vây,
| Yên thì phía xuống, phía này lại lên.
| Qua đèo nhớ vỗ cái yên,
| Bên kia dốc núi là miền chưa quen.
:::

## Đồng cỏ không cong

Bác giữ nhà gỗ đóng đinh xong thì nhớ ra đồng cỏ sau nhà. Mặt đất ở đó chỉ nhấp nhô vài mét, nhưng khách đi ra chỗ giặt vẫn hay lạc. Lấy cổng vườn làm gốc, đo $x$ và $y$ bằng trăm mét, thì độ cao tính bằng mét là

$$g(x,y)=x^3+y^3-3xy.$$

Độ dốc về phía đông là $3x^2-3y$, về phía bắc là $3y^2-3x$. Cả hai bằng $0$ khi $y=x^2$ và $x=y^2$. Suy ra $x=x^4$, tức là $x=0$ hoặc $x=1$, và có hai nơi ván nằm ngang: $(0;\ 0)$ ở cổng vườn, và $(1;\ 1)$.

Các độ cong là $a=6x$ và $c=6y$. Oliver ra cổng vườn rồi về báo rằng cả hai đều bằng $0$. Theo cậu, chỗ như thế chỉ đáng gắn một cái đĩa phẳng, và cậu bắt tay vào cưa luôn. Nhưng cậu quên độ cong hỗn hợp. Trong độ dốc $3x^2-3y$ có $y$, cứ đi về bắc là nó giảm: $b=-3$. Vậy tại cổng vườn $ac-b^2=0-9=-9$, và đó là cái yên.

![Hình 4. Đồng cỏ. Trên các đường màu đen, độ cao bằng 0. Chúng cắt nhau ở cổng vườn, còn quanh nơi kia thì đường mức khép thành vòng.](figs/04-vi.svg)

Muốn nhìn thấy cái yên, phải rời hướng của hai trục. Đi về đông bắc, với $x=y=t$, độ cao là $2t^3-3t^2$, và khi $t$ nhỏ thì số này âm ở cả hai bên. Đi về đông nam, với $x=t$ và $y=-t$, độ cao là $3t^2$, dương ở cả hai bên. Vậy mặt đất vẫn có thể cong, dù cả hướng đông lẫn hướng bắc đều không cong.

![Hình 5. Ba lần đi qua cổng vườn. Hai lần cho thấy cái yên, còn lần đi về phía đông thì không.](figs/05-vi.svg)

Tại $(1;\ 1)$ thì $a=6$, $b=-3$, $c=6$, và $ac-b^2=36-9=27$ là số dương. Khi đó $a$ quyết định, và nơi này là cái bát. Độ cao ở đó là $1+1-3=-1$: một chỗ trũng sâu một mét, nơi con la vẫn tìm được vũng nước của mình.

Độ cong hỗn hợp cũng có thể làm hỏng một nơi trông rất yên ổn. Bát canh thứ hai, $x^2+3xy+y^2$, có độ cong $2$ theo hướng đông và $2$ theo hướng bắc, cả hai đều dương. Nhưng độ cong hỗn hợp của nó là $3$, và $ac-b^2=4-9=-5$. (Ở truyện trước, ba con số của bát này là $1$, $\frac32$, $1$, và ta được $-\frac54$, bằng một phần tư số ở đây.)

## Con đường đã đi

![Hình 6. Từ ba độ cong đến một con số, rồi từ dấu của nó đến hình dạng.](figs/06-vi.svg)

Buổi chiều sương lại xuống, và công trình được đem ra thử. Giáo sư Abel bị gió lấy mất mũ dọc đường. Lên đến đỉnh, ông đưa tay ra và gặp một cái mũ trên đầu cọc, vừa khít. Ông đội luôn về nhà, cảm động vì người ta chu đáo đến thế. Người khách đi sau cũng đưa tay lên trong sương, nhưng chỉ sờ thấy đầu cọc trơ trụi. Ông ta không biết nên lên, nên xuống hay nên đi tiếp, và cứ đứng đó đến bữa tối.

Phép thử của ta cũng có một cây cọc trơ trụi như vậy. Khi $ac-b^2>0$ thì là cái mũ hoặc cái bát, khi $ac-b^2<0$ thì là cái yên. Còn khi $ac-b^2$ bằng $0$ thì đó là nơi như thế nào?

## Bí mật toán học

> **Tiêu chuẩn đạo hàm cấp hai:** giả sử mọi đạo hàm riêng cấp hai của $f$ liên tục ở gần $\mathbf a$, và $\nabla f(\mathbf a)=\mathbf 0$. Gọi $H$ là ma trận các đạo hàm riêng cấp hai tại $\mathbf a$.
>
> Nếu $H$ xác định dương thì $f$ có cực tiểu địa phương chặt tại $\mathbf a$. Nếu $H$ xác định âm thì $f$ có cực đại địa phương chặt. Nếu $H$ không xác định dấu thì $f$ không có cực trị tại đó.
>
> **Khi có hai ẩn:** gọi $a$ và $c$ là độ cong theo hướng $x$ và hướng $y$, $b$ là độ cong hỗn hợp, $D=ac-b^2$. Nếu $D>0$ và $a>0$ thì có cực tiểu. Nếu $D>0$ và $a<0$ thì có cực đại. Nếu $D<0$ thì không có cực trị.
>
> **Không trả lời:** nếu $D=0$ thì tiêu chuẩn này không cho biết gì.

Chữ đậm $\mathbf a$ là điểm đang xét, còn chữ thường $a$ là một số trong ma trận. $H$ gọi là ma trận Hesse. Khi có hai ẩn, hai hàng của nó là $a,b$ và $b,c$, và $D$ là định thức của nó. "Chặt" nghĩa là mọi chỗ khác ở gần đều cao hơn hẳn, hoặc thấp hơn hẳn. Tiêu chuẩn không nói "gần" là bao xa, và nó chỉ áp dụng cho nơi các độ dốc bằng $0$. Chẳng hạn ở nhà gỗ hai độ dốc đều là $300$, nên dù độ cong thế nào thì đó cũng không phải đỉnh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ba độ cong | Độ dốc trước cọc và sau cọc | Mô tả mặt đất cong ra sao |
| Tấm ván cong | Mũ, bát, yên | Thay cho mặt đất ở gần nơi ván nằm ngang |
| Bình phương và lập phương | Dải màu xanh | Biết vì sao được bỏ qua sai số nhỏ |
| $D=ac-b^2$ | Miếng gỗ trên đầu cọc | Quyết định bằng một cái dấu |
| Độ cong hỗn hợp | Cổng vườn ra đồng cỏ | Thấy cái yên mà hướng đông và hướng bắc không cho thấy |
| $D=0$ | Cây cọc trơ trụi | Biết lúc nào phải xem thêm |

## Thử nghĩ xem

1. Ở một nơi ván nằm ngang, $a=-2$, $c=-4$ và độ cong hỗn hợp $b=1$. Đó là nơi như thế nào?
2. Nếu $D>0$ thì $a$ và $c$ có thể trái dấu không?
3. Tìm các điểm dừng của $f(x,y)=x^2-2x+y^3-3y$ và cho biết mỗi điểm thuộc loại nào.

::: {.answers}
**Lời giải.** 1. $D=8-1=7$ dương và $a$ âm, nên đó là đỉnh. 2. Không. Nếu trái dấu thì $ac$ âm, và $ac-b^2$ còn nhỏ hơn nữa. 3. Hai độ dốc là $2x-2$ và $3y^2-3$, nên $x=1$ và $y=1$ hoặc $y=-1$. Các độ cong là $a=2$, $b=0$, $c=6y$. Tại $(1;\ 1)$ ta có $D=12$, đó là chỗ trũng với $f=-3$. Tại $(1;\ -1)$ ta có $D=-12$, đó là cái yên.
:::

## Ghi chú lịch sử

**Xét từng ẩn một thì dễ sai.** Năm 1759, Joseph-Louis Lagrange, khi ấy 23 tuổi, in một bài về giá trị lớn nhất và nhỏ nhất trong tập đầu tiên của một tạp chí mới ở Turin. Ông nhắc người đọc đừng chỉ xét từng ẩn một, vì cách ấy, theo lời ông, nhiều khi rất sai lầm. Với hai ẩn, ông nêu điều kiện: hai số đứng trước hai bình phương cùng dấu thì chưa đủ, tích của chúng còn phải lớn hơn bình phương của số hỗn hợp. Ông cũng nêu quy tắc cho ba ẩn.

*Nguồn: J. L. Lagrange, "Recherches sur la méthode de maximis et minimis", Miscellanea Taurinensia 1, 1759, bản dịch tiếng Anh của Ian Bruce, 17centurymaths.com.*
