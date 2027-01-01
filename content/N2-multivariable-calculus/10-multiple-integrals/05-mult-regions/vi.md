---
title: Cắt hướng nào cho đỡ mệt?
form: 2
quote: "Coi chừng cái đầu. Cầu thang không coi chừng giúp bạn đâu."
by: "Bảng treo trên cánh cửa dưới gầm cầu thang"
---

Trong cả kho tuyết, chỉ có căn phòng dưới gầm cầu thang là ai muốn đo cũng phải bỏ mũ. Phòng có ba bức tường. Bức thứ nhất chạy thẳng về bắc, dài một mét. Bức thứ hai đi tiếp từ đầu bắc ấy thẳng về đông, cũng dài một mét. Bức thứ ba chạy chéo dưới các bậc thang, từ góc đông bắc về lại góc tây nam. Trên bản đồ của cô bé Alice, ba góc phòng là $(0;\ 0)$, $(0;\ 1)$ và $(1;\ 1)$.

![Hình 1. Căn phòng dưới gầm cầu thang và sàn phòng trên bản đồ. Bức tường chéo là đường y = x. Phía nam của tường là hành lang.](figs/01-vi.svg)

"Sàn bốn góc thì hai người đã dạy tôi cắt rồi," ông bán sữa nói. "Cắt, ghi diện tích, cộng các lát. Nhưng ở đây mỗi nhát cắt lại dài một khác."

Chỗ khó chỉ có thế, và ta có thể viết thẳng chỗ khó ấy vào tích phân. Alice cắt thẳng về bắc, tại chỗ $x$. Dao của cô vào phòng ở bức tường chéo, tại $y=x$, và ra khỏi phòng ở tường bắc, tại $y=1$. Oliver cắt thẳng về đông, tại chỗ $y$. Dao của cậu vào ở tường tây, tại $x=0$, và ra ở bức tường chéo, tại $x=y$.

| Alice ở $x$ | $y$ chạy | Oliver ở $y$ | $x$ chạy |
|---:|---|---:|---|
| 0 | từ 0 đến 1 | 0 | không chạy |
| 0,25 | từ 0,25 đến 1 | 0,25 | từ 0 đến 0,25 |
| 0,5 | từ 0,5 đến 1 | 0,5 | từ 0 đến 0,5 |
| 1 | không chạy | 1 | từ 0 đến 1 |

Nếu $f(x,y)$ là chiều cao của tuyết thì hai cách cắt được viết như sau:

$$\int_0^1\int_x^1f(x,y)\,dy\,dx=\int_0^1\int_0^yf(x,y)\,dx\,dy$$

![Hình 2. Cùng một cái sàn, cắt về bắc và cắt về đông. Mỗi mũi tên là một nhát cắt, đi từ chỗ dao vào đến chỗ dao ra.](figs/02-vi.svg)

Vì sao được phép viết thế? Vì ta có thể vẽ một hình vuông bao quanh căn phòng rồi cho chiều cao bằng $0$ ở bên ngoài, như đã làm với căn phòng tròn của người thợ nề. Trên hình vuông, định lý Fubini cho cắt theo cả hai hướng. Trong mỗi nhát cắt, những chỗ cao $0$ chẳng thêm gì, nên ta cứ bắt đầu ở chỗ có tuyết và dừng ở chỗ hết tuyết. Các bức tường là những đường liền, không có bậc nhảy, nên có thể tích bằng 0 và không gây hại.

## Oliver ngoài hành lang

"Vậy chỉ việc đổi chỗ hai dấu, đổi chỗ hai chữ, thế là xong," Oliver nói. Cậu để nguyên các cận và viết $\int_x^1\int_0^1f\,dx\,dy$. Tích phân ngoài được tính sau cùng. Khi mọi lát đã cộng xong, trong kết quả của cậu vẫn còn một chữ $x$.

"Vậy là bao nhiêu tuyết?" ông bán sữa hỏi.

"Còn tùy $x$ ạ."

"$x$ nào?"

Oliver nhìn quanh phòng tìm $x$, nhưng con dao đã treo trên đinh, chẳng còn $x$ nào cả. **Cận của tích phân ngoài** phải là những con số, vì sau bước cuối cùng không được còn chữ nào đang chạy. **Cận của tích phân trong** thì được chứa chữ ở ngoài, vì suốt bước trong con dao đứng yên một chỗ.

Cậu thử lại: bên ngoài $x$ từ $0$ đến $1$, bên trong $y$ từ $0$ đến $x$. Trông ổn lắm. Cận nào cũng đúng quy tắc, và Oliver vác xẻng đi dọn đúng những chỗ mà các cận của cậu mô tả. Lát sau cậu quay lại, mồ hôi nhễ nhại. Cậu đã dọn sạch cái hành lang.

![Hình 3. Bên trái: y chạy từ x đến 1, đó là căn phòng. Bên phải: y chạy từ 0 đến x, đó là hành lang ở phía bên kia bức tường.](figs/03-vi.svg)

::: {.verse}
**Xúc nhầm hành lang**

| Hình thì chưa vẽ ra đâu,
| Cận trên cận dưới đổi đầu cho nhanh.
| Xúc xong mới ngó chung quanh:
| Tuyết trong phòng vẫn để dành đợi ta.
:::

Không có quy tắc nào biến các cận cũ thành các cận mới mà khỏi cần vẽ hình. Ta vẽ cái sàn, đặt dao theo hướng mới, rồi đọc xem dao vào ở đâu và ra ở đâu.

## Một hướng thì kẹt

Giờ đến tuyết. Ở phía nam tuyết thấp, càng về bắc càng cao, và tại mỗi chỗ tuyết cao $e^{y^2}$ đêximét. Alice cắt theo hướng của mình trước, và cô cần $\int_x^1e^{y^2}\,dy$. Cô đi tìm một hàm có đạo hàm là $e^{y^2}$. Ai cũng tưởng cứ tìm đủ lâu thì sẽ thấy. Thật ra tìm cả đời cũng không thấy. Joseph Liouville đã chứng minh rằng không có công thức nào ghép từ lũy thừa, căn, sin, lũy thừa của $e$ và logarit mà lại có đạo hàm ấy. Điều này ta đành tin lời ông. Diện tích dưới đường cong thì dĩ nhiên vẫn có, chỉ là không ai viết ra được bằng những ký hiệu quen thuộc.

Trước khi đọc tiếp, bạn đoán xem: có viết ra được thể tích của tuyết không?

Oliver cắt về đông. Dọc một nhát cắt như thế, $y$ không đổi, nên chiều cao $e^{y^2}$ cũng không đổi. Lát cắt của cậu chỉ là một hình chữ nhật, dài $y$ mét và cao $e^{y^2}$ đêximét.

![Hình 4. Bên trái: một nhát cắt về bắc, nằm dưới một đường cong mà diện tích không có công thức. Bên phải: ba nhát cắt về đông, nhát nào cũng là hình chữ nhật.](figs/04-vi.svg)

Diện tích của lát là $y\,e^{y^2}$, và thừa số $y$ mới xuất hiện ấy chính là thứ mà Alice thiếu. Hàm $\frac12e^{y^2}$ có đạo hàm đúng bằng $y\,e^{y^2}$:

$$\int_0^1\int_0^ye^{y^2}\,dx\,dy=\int_0^1y\,e^{y^2}\,dy=\frac12e^1-\frac12e^0=\frac{e-1}2\approx0{,}859$$

Một lớp dày một đêximét trên một mét vuông là $100$ lít, vậy ở đây có gần $86$ lít, tức là tám ly rưỡi sữa. Hai thứ tự cho cùng một số, nhưng một trong hai thì không ai tính tay cho xong được. Vì thế, khi một tích phân bị kẹt, ta vẽ cái sàn ra và thử hướng kia.

## Một vũng sữa, và một cái sàn chẳng chịu hướng nào

Trong căn phòng phía bắc có người làm đổ sữa. Vũng sữa loang từ rãnh nước $y=x^2$ lên đến bậc thềm $y=x$, với $x$ từ $0$ đến $1$, và ông bán sữa muốn biết phải lấy cái khăn rộng chừng nào. Muốn tính diện tích, ta cho chiều cao bằng $1$. Cắt về bắc thì mỗi nhát dài $x-x^2$. Cắt về đông thì $x$ chạy từ $y$ đến $\sqrt y$:

$$\int_0^1(x-x^2)\,dx=\frac12-\frac13=\frac16\qquad\int_0^1(\sqrt y-y)\,dy=\frac23-\frac12=\frac16$$

Vậy cả hai cận đều có thể là hàm. Điều cần nhớ là trên đường đi, dao gặp đường nào trước.

Có những cái sàn không hợp với hướng nào. Căn kho lớn rộng $2$ mét mỗi chiều, nhưng góc đông bắc bị khuyết một ô $1$ nhân $1$. Dao cắt về bắc lúc đầu ra khỏi phòng tại $y=2$, về sau lại ra tại $y=1$. Khi ấy ta dựng một bức vách mỏng tại $x=1$, tính tích phân ở mỗi bên rồi cộng lại: $2+1=3$ mét vuông. Bức vách có thể tích bằng 0, nên không có gì bị đếm hai lần.

![Hình 5. Bên trái: vũng sữa giữa rãnh nước và bậc thềm, với một nhát cắt theo mỗi hướng. Bên phải: cái sàn khuyết góc, được một bức vách chia làm hai phần.](figs/05-vi.svg)

## Những lát nằm ngang

Ở góc sân, tuyết trượt từ mái xuống thành một đống có ba mặt phẳng tựa vào hai bức tường và mặt đất. Đống tuyết vươn ra $a=2$ mét về đông, $b=1{,}5$ mét về bắc, và cao $c=1{,}2$ mét. Lần này hai bạn cầm dao nằm ngang. Làm thế cũng được, vì định lý Fubini đúng cả với ba hướng: ta cắt khối tuyết thành những lát nằm ngang, rồi cộng diện tích của chúng từ dưới lên trên. Lát ở độ cao $z$ là một tam giác giống tam giác trên mặt đất, chỉ có điều mọi chiều dài đều nhỏ đi $1-\frac zc$ lần. Diện tích có hai chiều, nên phải nhân với hệ số ấy hai lần:

$$S(z)=\frac{ab}2\Big(1-\frac zc\Big)^2$$

| Độ cao $z$ | 0 | 0,3 | 0,6 | 0,9 | 1,2 |
|---|---:|---:|---:|---:|---:|
| Hệ số $1-\frac zc$ | 1 | 0,75 | 0,5 | 0,25 | 0 |
| Diện tích, mét vuông | 1,5 | 0,844 | 0,375 | 0,094 | 0 |

Cộng các lát lại, ta được $\frac{ab}2\cdot\frac c3=\frac{abc}6=0{,}6$ mét khối. Đó là một phần sáu cái hộp có cùng ba cạnh.

Ta cũng có thể nhìn đống tuyết từ trên xuống, như với mọi đống tuyết khác trong nhà này. Sàn của đống tuyết là một tam giác, và phía trên chỗ $(x;\ y)$, tuyết bắt đầu từ độ cao $0$ và hết ở mặt nắp, tại $c\,(1-\frac xa-\frac yb)$. Khi ấy cận của tích phân trong cùng là hai độ cao, nắp dưới và nắp trên, rồi đến hai tích phân nữa trên mặt sàn. Cách này cũng cho $0{,}6$. (Con số đã được tính sẵn.) Còn cầm dao nằm ngang thì chỉ cần một tích phân duy nhất.

![Hình 6. Đống tuyết ở góc sân với các lát nằm ngang, và các lát ấy nhìn từ trên xuống. Ở nửa chiều cao, diện tích chỉ còn một phần tư.](figs/06-vi.svg)

"Nhưng nếu đống tuyết bị xô nghiêng thì sao?" ông bán sữa hỏi. Ông sợ rằng đống nghiêng thì chứa nhiều tuyết hơn. Bạn hãy lấy một chồng giấy và đẩy cho nghiêng đi. Tờ nào vẫn rộng bằng tờ nấy, chỉ dời sang chỗ khác. Nếu hai khối có các lát cùng diện tích ở mọi độ cao thì cùng một tích phân cho ra cả hai thể tích, nên hai thể tích bằng nhau. Đó là **nguyên lý Cavalieri**.

![Hình 7. Một chồng thẳng và một chồng nghiêng. Ở mỗi độ cao, hai lát có cùng diện tích, nên hai thể tích bằng nhau.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Con đường từ căn phòng dưới gầm cầu thang đến những lát nằm ngang.](figs/08-vi.svg)

Giờ thì phòng nào ông bán sữa cũng dám mua. Ông ngồi xuống hai cái bình sữa bằng sắt mà sáng nay ông đã nhét đầy tuyết, và thấy mình ngồi lệch hẳn một bên. Cả hai bình đều đầy đến miệng. Vậy mà một bình lún xuống đất sâu hơn bình kia nhiều. Chẳng lẽ lít tuyết này lại không nặng bằng lít tuyết kia?

## Bí mật toán học

> **Cắt về bắc:** cho $g\le h$ liên tục trên $[a;b]$, cho $D$ là cái sàn với $a\le x\le b$ và $g(x)\le y\le h(x)$, và cho $f$ liên tục trên $D$. Khi đó
>
> $$\iint_Df\,dA=\int_a^b\int_{g(x)}^{h(x)}f(x,y)\,dy\,dx$$
>
> **Cắt về đông:** nếu $D$ là cái sàn với $c\le y\le d$ và $p(y)\le x\le q(y)$, với $p\le q$ liên tục, thì
>
> $$\iint_Df\,dA=\int_c^d\int_{p(y)}^{q(y)}f(x,y)\,dx\,dy$$
>
> **Khối nằm giữa hai nắp:** nếu $E$ nằm phía trên sàn $D$, giữa hai độ cao $\varphi(x,y)\le\psi(x,y)$, với $\varphi$, $\psi$ và $f$ liên tục, thì
>
> $$\iiint_Ef\,dV=\iint_D\int_{\varphi(x,y)}^{\psi(x,y)}f(x,y,z)\,dz\,dA$$
>
> **Những lát nằm ngang:** nếu lát của $E$ ở độ cao $z$ có diện tích $S(z)$, với $z$ từ $c$ đến $d$, thì $v(E)=\int_c^dS(z)\,dz$.

Cách đọc các ký hiệu: $g(x)$ là chỗ nhát cắt tại $x$ đi vào sàn, còn $h(x)$ là chỗ nhát cắt ấy đi ra. Hai hàm $p$ và $q$ làm đúng việc đó cho những nhát cắt về đông. Các cận ngoài $a$, $b$, $c$, $d$ là những con số. Hai chữ Hy Lạp $\varphi$ (phi) và $\psi$ (psi) là nắp dưới và nắp trên của một khối. Sàn nào hợp với cả hai hướng thì cho hai tích phân lặp có cùng giá trị.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cận của tích phân trong | Chỗ dao vào và chỗ dao ra | Lấy tích phân trên một cái sàn có hình tùy ý |
| Cận ngoài là những con số | Tìm khắp phòng không thấy $x$ | Nhận ra ngay một chỗ sai |
| Đổi thứ tự | Oliver ngoài hành lang | Vẽ sàn trước, rồi đọc lại các cận |
| Hướng dễ hơn | Hình chữ nhật thay cho đường cong | Tính cho xong một tích phân bị kẹt |
| Bức vách mỏng | Cái sàn khuyết góc | Chia cái sàn không hợp với hướng nào |
| Những lát nằm ngang | Chồng giấy nghiêng | So hai thể tích mà không cần đến nắp |

## Thử nghĩ xem

1. Vì sao các cận trong $\int_0^y\int_0^1f\,dx\,dy$ không bao giờ tả được một căn phòng?
2. Hãy viết $\int_0^1\int_y^1\sin(x^2)\,dx\,dy$ theo thứ tự kia rồi tính.
3. Nếu vũng sữa sâu $xy$ chứ không phải $1$ thì sao? Hãy tính thể tích theo cả hai thứ tự.

::: {.answers}
**Lời giải.** 1. Tích phân ngoài được tính sau cùng, mà ở đó chính $y$ đang chạy. Cận của tích phân ấy không thể lại là $y$. Kết quả sẽ còn một chữ, trong khi thể tích của tuyết trong phòng là một con số. 2. Cái sàn là $0\le y\le x\le1$. Cắt về bắc thì $y$ chạy từ $0$ đến $x$: $\int_0^1\int_0^x\sin(x^2)\,dy\,dx=\int_0^1x\sin(x^2)\,dx=\frac{1-\cos1}2\approx0{,}230$. 3. Cắt về bắc: $\int_0^1x\cdot\frac{x^2-x^4}2\,dx=\frac12(\frac14-\frac16)=\frac1{24}$. Cắt về đông: $\int_0^1y\cdot\frac{y-y^2}2\,dy=\frac12(\frac13-\frac14)=\frac1{24}$.
:::

## Ghi chú lịch sử

**Những lát cắt ở Trung Hoa.** Zu Geng sinh khoảng năm 450 ở Kiến Khang, nay là Nam Kinh. Cha ông là nhà toán học và thiên văn Zu Chongzhi, và chính người cha dạy toán cho ông. Ta biết công trình của ông nhờ Li Chunfeng chép lại trong lời chú giải bộ sách nổi tiếng "Cửu chương toán thuật". Ở đó có quy tắc: nếu hai khối cùng chiều cao có các lát theo cùng một tỉ số ở mọi độ cao thì hai thể tích cũng theo tỉ số ấy. Nhờ quy tắc này, Zu Geng tìm ra thể tích hình cầu. Hơn một nghìn năm sau, Cavalieri dùng cùng quy tắc ấy ở Ý, và ở châu Âu quy tắc mang tên ông.

*Nguồn: MacTutor History of Mathematics, "Zu Geng" và "Bonaventura Francesco Cavalieri".*

**Một tu sĩ với chồng lát cắt.** Bonaventura Cavalieri vào dòng tu Jesuati ở Milan năm 1615. Năm 1627 ông viết thư báo cho Galileo rằng cuốn sách hình học của mình đã xong, nhưng mãi đến năm 1635 sách mới được in. Trong sách, một khối được ghép từ vô số lát song song, và nếu đẩy các lát sang một bên thì thể tích của khối vẫn giữ nguyên. Một lát như thế đúng ra là cái gì thì cuốn sách nói không rõ, và sách bị nhiều người công kích. Dù vậy Galileo vẫn tiến cử ông: từ thời Archimedes, Galileo viết, hiếm ai đi sâu vào hình học đến thế. Ngày nay, mỗi lát là một diện tích, tức là một con số, và tích phân cộng các diện tích ấy lại.

*Nguồn: MacTutor History of Mathematics, "Bonaventura Francesco Cavalieri".*
