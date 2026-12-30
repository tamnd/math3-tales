---
title: Những viên gạch xây nên thế giới
form: 2
quote: "Cứ lát tôi vào đường bao nhiêu lần cũng được. Con đường chẳng hay biết gì đâu."
by: "Viên gạch nhỏ nhẵn bóng trên xe của Oliver"
---

Bác William thợ xây tin rằng trên đời chỉ có hai loại gạch: loại đưa ta đến chỗ mới và loại chỉ tổ nặng xe.

Sáng thứ ba hôm ấy bác lát một lối đi qua đồng cỏ, bắt đầu từ hòm đồ nghề. Gạch của bác không giống gạch thường, vì mỗi viên là một mũi tên. Viên $(2;1)$ đưa ta sang phải hai bước, lên trên một bước. Có thể đặt nguyên viên, có thể kéo giãn ra, cũng có thể quay ngược lại, nói cách khác là đặt $a$ lần, với $a$ là số thực tùy ý. Cô bé Alice và cậu Oliver đến thì bác đang làm dở. Hai bạn đem câu hỏi cuối truyện trước ra hỏi bác. Một mũi tên vào không gian con thì phải cho những ai vào theo?

Bác William lấy bay chỉ dọc lối đi. Với viên $\mathbf u=(2;1)$, bác đặt được $a\mathbf u=(2a;a)$ với mọi số $a$, và thành một đường thẳng đi qua hòm đồ nghề. Cổng thứ ba bắt phải cho hết các bội ấy vào. Ngoài ra không cần thêm ai nữa, vì riêng đường thẳng này đã qua được cả ba cổng. Với một mũi tên, câu trả lời là một đường thẳng.

## Cái giếng

Nhưng giếng lại nằm ở điểm $(4;5)$. Trên đường thẳng kia, số thứ nhất luôn gấp đôi số thứ hai, nên giếng không nằm trên đó. Bác William bèn lấy thêm viên thứ hai trong đống, $\mathbf v=(1;2)$. Một viên thứ nhất, hai viên thứ hai, đặt nối đuôi nhau, là vừa đúng tới giếng:

$$1\cdot(2;1)+2\cdot(1;2)=(4;5)$$

Một tổng như thế, gồm bao nhiêu lần viên này cộng bao nhiêu lần viên kia, gọi là một **tổ hợp tuyến tính** của hai viên. Tổ hợp tuyến tính chỉ dùng đúng hai việc làm được trong một thế giới là cộng và nhân với một số. Tất cả các tổ hợp tuyến tính của $\mathbf u$ và $\mathbf v$ gộp lại gọi là **không gian sinh bởi** $\mathbf u$ và $\mathbf v$, tiếng Anh là *span*.

![Hình 1. Chỉ có viên thứ nhất thì được một đường thẳng. Thêm viên thứ hai, bác William tới được giếng.](figs/01-vi.svg)

Không gian sinh bởi hai viên này rộng đến đâu? Ngồi mò từng số thì mất cả buổi sáng, chi bằng hỏi luôn cho một điểm $(x;y)$ bất kỳ. Ta cần $a$ và $b$ sao cho $a(2;1)+b(1;2)=(x;y)$. Đó là hệ hai phương trình $2a+b=x$ và $a+2b=y$. Như ở chương về hệ phương trình, ta lấy phương trình này trừ phương trình kia cho đến khi chỉ còn một ẩn. Hai lần phương trình đầu là $4a+2b=2x$, trừ đi phương trình sau thì còn $3a=2x-y$. Tương tự, hai lần phương trình sau trừ phương trình đầu cho $3b=2y-x$. Vậy nếu có thì chỉ có thể là

$$a=\frac{2x-y}{3},\qquad b=\frac{2y-x}{3}.$$

Thay trở lại xem sao. Ba lần $2a+b$ bằng $2(2x-y)+(2y-x)=3x$, còn ba lần $a+2b$ bằng $(2x-y)+2(2y-x)=3y$. Cả hai phương trình đều đúng, vậy điểm nào cũng tới được.

| Nơi đến | Số lần $(2;1)$ | Số lần $(1;2)$ |
|---|---:|---:|
| giếng $(4;5)$ | $1$ | $2$ |
| $(3;3)$ | $1$ | $1$ |
| $(-1;1)$ | $-1$ | $1$ |
| $(1;0)$ | $\tfrac23$ | $-\tfrac13$ |
| hòm đồ nghề $(0;0)$ | $0$ | $0$ |

Hai viên gạch sinh ra cả cánh đồng, đến tận hàng rào và cả bên kia hàng rào. Muốn biết một vector có thuộc không gian sinh bởi vài vector khác hay không, lúc nào cũng làm như vậy: viết ra một hệ phương trình rồi xem hệ có nghiệm không.

![Hình 2. Hai viên gạch trải lên mặt phẳng một tấm lưới nghiêng. Trên lưới ấy, giếng cách gốc một bước theo viên thứ nhất và hai bước theo viên thứ hai.](figs/02-vi.svg)

## Xe gạch của Oliver

Mười một giờ, Oliver quay lại với một chiếc xe đẩy. Hai viên đã xây được cả cánh đồng, cậu nghĩ, thì năm viên phải xây được nhiều hơn chứ. Cậu chở đến viên $(3;3)$, viên $(4;2)$ và một viên nhỏ nhẵn bóng, $(0;0)$, chẳng nặng gì nên đẩy rất nhẹ.

Bác William ngắm nghía cả ba với vẻ trân trọng, vì Oliver đang thở không ra hơi. Rồi bác đặt từng viên xuống cạnh hai viên cũ.

| Viên gạch | Đi bằng gạch cũ | Thêm được chỗ nào |
|---|---|---|
| $(3;3)$ | $\mathbf u+\mathbf v$ | không |
| $(4;2)$ | $2\mathbf u$ | không |
| $(0;0)$ | $0\mathbf u+0\mathbf v$ | không |

Viên gạch nào đã nằm trong không gian sinh bởi những viên khác thì lối đi nào cũng bỏ nó ra được. Ở đâu người ta đặt bốn lần $(3;3)$, ta thay bằng bốn lần $\mathbf u$ và bốn lần $\mathbf v$. Lối đi $2\mathbf u+1\mathbf v+4\,(3;3)$ trở thành $6\mathbf u+5\mathbf v$ và vẫn dừng đúng chỗ cũ. Vậy thêm một viên như thế, không gian sinh vẫn y nguyên. Vứt viên ấy đi cũng y nguyên.

![Hình 3. Viên (3; 3) đi đến đúng chỗ mà mỗi loại gạch cũ một viên cũng đến được, chẳng mở ra chỗ nào mới.](figs/03-vi.svg)

::: {.verse}
**Quà cho bác William**

| Cậu lôi xe gạch đường xa,
| Mồ hôi nhễ nhại: "Cháu quà bác đây!"
| Bác rằng: "Gạch đẹp lắm thay,
| Mà đi khắp chốn vẫn ngay chỗ này."
:::

Cũng phải công bằng với viên $(3;3)$. Nếu viên ấy đến trước, rồi mới đến $(1;2)$, thì chính $(2;1)$ mới là viên thừa, vì $(2;1)=(3;3)-(1;2)$. Thừa không phải là tính xấu của một viên gạch. Thừa hay không còn tùy ở đó đã có những viên nào. Đếm gạch cũng chẳng biết được gì mấy: $(2;1)$ và $(4;2)$ là hai viên, nhưng cùng nằm dọc theo một đường thẳng, và nếu chỉ có hai viên ấy thì bác William chẳng bao giờ thấy giếng.

## Phải cho những ai vào

Bây giờ trả lời được câu hỏi ở cửa, dù có bao nhiêu khách. Cho các vector $\mathbf v_1,\dots,\mathbf v_k$ vào một không gian con. Theo cổng thứ ba, các bội của họ phải vào theo. Theo cổng thứ hai, tổng của các bội ấy cũng phải vào. Gộp lại, đó chính là không gian sinh bởi họ. Có cần thêm ai nữa không? Không, vì tập hợp này tự nó đã qua được ba cổng. Không lấy viên nào thì được vector $\mathbf 0$. Hai lối đi cộng lại vẫn là một lối đi, vì $a\mathbf v_1$ với $a'\mathbf v_1$ thành $(a+a')\mathbf v_1$, và với từng viên khác cũng thế. Còn một lối đi đem nhân với một số thì vẫn là lối đi. Vậy không gian sinh bởi các vị khách là không gian con nhỏ nhất chứa họ. Không gian con nào khác có họ bên trong thì cũng phải chứa trọn nó.

![Hình 4. Không viên nào, một viên, hai viên. Không gian sinh chỉ rộng thêm khi có viên gạch chỉ ra bên ngoài.](figs/04-vi.svg)

Thế xe trống thì sao? Chuyện này bác William nghĩ đã bao nhiêu buổi sáng. Không gian con nhỏ nhất là ông vua ở trang bốn mươi, nên khi chẳng có viên gạch nào, không gian sinh là $\{\mathbf 0\}$.

::: {.verse}
**Chiếc xe trống**

| Một viên: một con đường.
| Hai viên: cả cánh đồng.
| Viên thứ ba đặt xuống,
| Thêm chỗ nào không? Không.
|
| Xe trống trơn cũng được,
| Vẫn có chỗ để ngồi:
| Ngay nơi ta cất bước,
| Có một chỗ ấy thôi.
:::

## Bộ gạch khác, cùng một thế giới

Đâu cứ phải là mũi tên mới thành vector, và gạch cũng vậy. Thế giới $\mathcal P_2$ sinh bởi $1$, $x$ và $x^2$, vì đa thức $3-2x+5x^2$ chẳng qua là $3$ lần viên thứ nhất, $-2$ lần viên thứ hai và $5$ lần viên thứ ba. Nhưng bác William từng quen một người xây đúng thế giới ấy bằng $1$, $1+x$ và $1+x+x^2$. Ông ta lo $x^2$ trước, rồi đến $x$, sau cùng mới đến số hạng tự do. Chỉ viên thứ ba có $x^2$, nên cần $5$ viên. Chúng mang theo $5x$, trong khi ta muốn $-2x$, vậy cần $-7$ viên thứ hai. Lúc này ở chỗ số hạng tự do có $5-7=-2$, mà ta muốn $3$, nên thêm $5$ viên thứ nhất.

$$3-2x+5x^2=5\,(1+x+x^2)-7\,(1+x)+5\cdot1$$

![Hình 5. Cùng một đa thức, xây bằng hai bộ gạch. Trong mỗi cột, các hệ số của 1, x và x² được cộng lại.](figs/05-vi.svg)

Đa thức nào bậc không quá $2$ cũng làm được như vậy. Nhìn $x^2$ thì biết cần bao nhiêu viên thứ ba, nhìn chỗ còn thiếu ở $x$ thì biết cần bao nhiêu viên thứ hai, rồi chỗ còn thiếu ở số hạng tự do cho biết số viên thứ nhất. Viên đến sau không làm hỏng việc đã xong, vì trong viên ấy không có lũy thừa cao hơn. Một thế giới có thể sinh ra từ nhiều bộ gạch khác nhau, và ta chọn bộ nào tiện tay. Nhưng chỉ hai viên $1+x$ và $x+x^2$ thì không đủ. Nếu $1+x^2$ bằng $a(1+x)+b(x+x^2)$ thì $a=1$ do số hạng tự do, $b=1$ do $x^2$, và thế là ở giữa dư ra $2x$ mà chẳng ai đặt mua.

| Thế giới | Bộ gạch sinh ra nó |
|---|---|
| mặt phẳng $\mathbb R^2$ | $(2;1)$, $(1;2)$ |
| đường thẳng $x=y$ trong $\mathbb R^2$ | $(1;1)$ |
| các đa thức $\mathcal P_2$ | $1$, $x$, $x^2$, hoặc $1$, $1+x$, $1+x+x^2$ |
| $\{\mathbf 0\}$ | không cần viên nào |
| mọi đa thức | không bộ hữu hạn nào đủ |

Hàng cuối của bảng làm Oliver mất cả buổi chiều. Cậu muốn xây *mọi* đa thức nên viết ra những bộ gạch mỗi lúc một dài. Nhưng bộ nào cũng có một bậc cao nhất, chẳng hạn $8$. Cộng và nhân với số thì không bao giờ tạo ra một lũy thừa chưa có, nên $x^9$ vẫn ở ngoài.

## Con đường đã đi

![Hình 6. Từ một viên gạch đến không gian sinh bởi cả bộ.](figs/06-vi.svg)

Gạch có ích ở chỗ này. Một thế giới có thêm ai khác ngoài vector-không là đã có vô số vector, chẳng ai viết ra cho hết. Nhưng nếu thế giới ấy sinh bởi ba vector thì chỉ cần viết ba vector ấy, rồi ghi mỗi vector khác bằng ba con số. Chữ trên nhiều màn hình được lưu theo cách đó. Hãy hình dung một ngòi bút vẽ một đoạn cong của chữ cái, và gọi $t$ là thời gian, từ $0$ lúc đặt bút đến $1$ lúc nhấc bút. Khi ấy độ cao của ngòi bút là một tổ hợp của ba đa thức theo $t$. Đó là ba viên gạch $(1-t)^2$, $2t(1-t)$ và $t^2$, thêm một bộ nữa sinh ra các đa thức bậc không quá $2$. Mỗi loại dùng bao nhiêu viên thì xem độ cao của ba điểm cho trước. Ngòi bút sang phải bao xa cũng tính y như thế. Vậy máy chỉ cần giữ ba điểm, rồi mỗi lần cần lại vẽ ra đoạn cong.

![Hình 7. Ba điểm là đủ cho một đoạn cong của chữ cái. Ở bên phải, mỗi đường cong là một viên gạch, và độ cao cho biết vào lúc t điểm ấy góp bao nhiêu. Điểm 2 không bao giờ góp quá một nửa, nên đoạn cong chỉ uốn về phía điểm ấy.](figs/07-vi.svg)

Cuối ngày, bác William cầm hai viên gạch trên tay và ghi chúng thành hai cột của một bảng nhỏ, trông như bảng tính tiền công. Nhưng loại bảng này Alice đã gặp rồi. Đó là một ma trận, mà ma trận là một cỗ máy: một bộ số đi vào, một bộ số khác đi ra. Nếu các cột của nó là gạch thì cỗ máy ấy xây được những gì? Và dọc đường, cỗ máy có đánh mất thứ gì không?

## Bí mật toán học

> **Định nghĩa.** Cho $\mathbf v_1,\dots,\mathbf v_k$ là các vector của một không gian vector thực $V$. Một **tổ hợp tuyến tính** của chúng là một vector $a_1\mathbf v_1+\dots+a_k\mathbf v_k$ với $a_1,\dots,a_k\in\mathbb R$. Tập hợp tất cả các vector ấy là **không gian sinh bởi** $\mathbf v_1,\dots,\mathbf v_k$, viết là $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$. Không gian sinh bởi danh sách rỗng là $\{\mathbf 0\}$.
>
> **Định lý.** $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$ là một không gian con của $V$ chứa $\mathbf v_1,\dots,\mathbf v_k$, và mọi không gian con của $V$ chứa các vector ấy đều chứa cả nó.
>
> **Định lý.** Nếu $\mathbf w$ thuộc $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$ thì $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k,\mathbf w)=\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$.

Cách đọc ký hiệu: chữ $k$ là số viên gạch, còn những con số nhỏ dưới chân các chữ là tên của từng viên. Dấu ngoặc nhọn trong $\{\mathbf 0\}$ nghĩa là "tập hợp chỉ có một phần tử này".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp tuyến tính | Một viên thứ nhất, hai viên thứ hai, nối đuôi nhau | Nói một vector được làm ra thế nào |
| Không gian sinh | Mọi chỗ bác William lát gạch tới được | Tả một thế giới vô hạn bằng vài viên gạch |
| Có thuộc hay không? | Cái giếng và hai phương trình | Giải một hệ là biết |
| Viên gạch thừa | $(3;3)$ nằm dọc lối $\mathbf u+\mathbf v$ | Rút ngắn danh sách mà không mất chỗ nào |
| Không gian con nhỏ nhất | Một vị khách ở cửa, cùng tất cả những ai phải vào theo | Biết ai phải vào, và không cần ai hơn nữa |
| Không có bộ hữu hạn | $x^9$ đứng ngoài một bộ chỉ có đến $x^8$ | Thấy có thế giới lớn hơn mọi xe gạch |

## Thử nghĩ xem

1. Những vector nào của $\mathbb R^3$ thuộc không gian sinh bởi $(1;1;0)$ và $(0;1;1)$? $(2;1;-1)$ có thuộc không? Còn $(1;0;1)$?
2. Oliver có hai viên $(2;1)$ và $(1;2)$, nhưng hôm nay cậu chỉ được đặt mỗi loại một số nguyên lần, xuôi hay ngược tùy ý. Cậu còn tới được $(1;0)$ không?
3. Trong một danh sách vector có vector $\mathbf 0$. Bỏ $\mathbf 0$ ra thì không gian sinh bởi danh sách ấy có đổi không?

::: {.answers}
**Lời giải.** 1. Các tổ hợp là $a(1;1;0)+b(0;1;1)=(a;a+b;b)$. Vậy số ở giữa phải bằng tổng hai số kia. $(2;1;-1)$ thuộc, với $a=2$ và $b=-1$. $(1;0;1)$ thì không, vì $1+1=2$. 2. Không. Cậu cần $\tfrac23$ viên thứ nhất, và công thức tính $a$ không cho lựa chọn nào khác. Không gian sinh bởi hai viên gạch cần đến mọi số thực. 3. Không. Trong tổ hợp nào ta cũng bỏ được $a\mathbf 0=\mathbf 0$. Nếu danh sách chỉ có mỗi $\mathbf 0$ thì còn lại danh sách rỗng, và không gian sinh bởi nó cũng là $\{\mathbf 0\}$.
:::

## Ghi chú lịch sử

**Những chữ cái ghép từ cung cong.** Chữ trên màn hình ít khi là ảnh chụp của chữ. Trong định dạng TrueType, một chữ cái được tả bằng đường viền của nó. Đường viền gồm các đoạn thẳng và các đoạn cong, và tài liệu của định dạng này nói rằng các đoạn cong là đường Bézier bậc hai, cho bởi những điểm nằm *trên* đường cong và những điểm nằm *ngoài* đường cong. Bậc hai nghĩa là không có lũy thừa nào cao hơn $t^2$. Vậy mỗi cung là một tổ hợp của ba điểm, và ba hệ số chính là ba đa thức ở Hình 7. Khi cần chữ cỡ khác, trước hết máy phóng to hay thu nhỏ các điểm, rồi mới vẽ đường cong từ các điểm ấy.

*Nguồn: "TrueType fundamentals", tài liệu OpenType 1.9.1, Microsoft.*
