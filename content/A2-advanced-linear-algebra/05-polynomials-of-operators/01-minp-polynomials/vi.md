---
title: Đem chia một công thức
form: 2
quote: "Ai tháo rời một tấm thẻ thì phải xếp các mảnh lại đúng thứ tự. Không có thứ tự nào đúng. Nhưng vẫn phải xếp lại."
by: "Tờ thông báo dán trong ngăn kéo"
---

Ngăn kéo của phòng vẽ dài mười một mét, còn phòng vẽ dài có bảy mét. Ai cần một tấm thẻ ở tận cuối thì phải ra khỏi cửa, băng qua hành lang rồi vào phòng nồi hơi, vì đuôi ngăn kéo thò qua tường sang bên ấy. Bác thợ lò vẫn phơi tất trên đó.

Ngồi ở đầu này là bà họa viên của Xưởng Tối. Bà gài mỗi bên tai một cây bút chì, tay cầm cây thứ ba, và vẽ bản vẽ cho những cỗ máy không ai được phép mở ra.

Alice hỏi bà bằng giọng khe khẽ, vì dưới này ai cũng nói nhỏ. Ở chương 4, cô bé đã thấy một cỗ máy có thể có nhiều phòng, và thứ gì ở phòng nào thì ở yên trong phòng ấy. Nhưng giờ cô không có bản vẽ, chỉ có mấy mặt số và một cái nút. Cô vặn cho mỗi mặt số chỉ một con số, thế gọi là một cú đẩy. Bấm nút một lần là máy chạy một nhịp, và các mặt số chỉ những con số mới. Chỉ bằng cách ấy thì có tìm ra các phòng không?

"Tìm được," bà họa viên đáp, "nhưng trước hết phải học cách cắt một công thức."

Công thức dặn ta phải làm gì với các nhịp máy. Chẳng hạn: lấy cú đẩy nhân 3. Chạy một nhịp, đọc mặt số rồi nhân 2. Chạy thêm một nhịp, đọc nữa. Cộng hết lại. Ghi lên thẻ thì thành $3+2x+x^2$. Số mũ của $x$ đếm số nhịp.

![Hình 1. Một tấm thẻ và công thức ghi trên đó. Mỗi lũy thừa của x ứng với một số nhịp.](figs/01-vi.svg)

Sách toán gọi một công thức như thế là **đa thức** của $x$. Các con số đứng trước là **hệ số**, lấy trong một trường, tức là một tập hợp số mà ở đó ta cộng, trừ, nhân, chia được (chỉ không chia được cho 0), chẳng hạn các phân số, tức là các số hữu tỉ, hoặc các giờ của chiếc đồng hồ năm giờ ở chương 1. Số mũ lớn nhất thật sự có mặt gọi là **bậc**, và hệ số đi cùng số mũ ấy là hệ số cao nhất. Công thức trên thẻ vừa rồi có bậc 2.

## Tấm thẻ chẳng nói gì

Oliver được giao việc dọn dẹp. Cậu bắt đầu từ xấp thẻ dành cho chiếc đồng hồ hai giờ. Đồng hồ này chỉ biết 0 và 1, và ở đó $1+1$ bằng 0. Có một tấm ghi $x^2+x$. Cậu thử giờ 0, được $0+0=0$. Cậu thử giờ 1, được $1+1=0$.

"Hỏi gì tấm này cũng đáp số 0," Oliver nói, rồi ném luôn vào sọt giấy. Tấm thẻ rơi trúng con mèo Euclid, vì con mèo sống trong cái sọt ấy.

Bà họa viên nhặt tấm thẻ lên, phủi sạch lông mèo. Oliver mới hỏi tấm thẻ về hai giờ của chiếc đồng hồ, bà bảo, mà ở phòng vẽ này sắp có thứ khác được đem thế vào chỗ $x$.

Vậy công thức chính là danh sách các hệ số của mình. Hai công thức bằng nhau khi và chỉ khi hai danh sách giống hệt nhau. Thẻ $x^2+x$ có danh sách $0,1,1$, còn công thức 0 thì hệ số nào cũng bằng 0. Trên đồng hồ hai giờ, hai tấm cho cùng giá trị ở cả hai giờ, thế mà vẫn là hai tấm thẻ khác nhau.

![Hình 2. Hai tấm thẻ dành cho đồng hồ hai giờ. Giá trị ở cả hai giờ đều như nhau, nhưng danh sách hệ số thì khác.](figs/02-vi.svg)

## Mười bảy chia năm

Trên bàn có hai tấm thẻ, $x^3-1$ và $x^2-1$. Thẻ nào có chung một mảnh thì đứng chung một ngăn. Mảnh ở đây là một **nhân tử** có bậc từ 1 trở lên. Chẳng hạn $x+1$ là một mảnh của $x^2-1$, vì $x^2-1=(x+1)(x-1)$. Oliver chồng hai tấm lên nhau, giơ trước ngọn đèn mà soi, và thấy rõ nhất là ngọn đèn.

"Cháu chia 17 cho 5 thế nào?" giáo sư Abel hỏi. Từ bữa sáng đến giờ ông vẫn gọt mãi một cây bút chì.

Ta bớt 5 đi ba lần thì còn 2. Đến đó phải dừng, vì 2 nhỏ hơn 5. Với công thức, nhỏ hơn nghĩa là có bậc thấp hơn, mọi thứ khác giữ nguyên. Ta bớt đi $x$ lần $x^2-1$, cốt cho lũy thừa cao nhất mất đi:

$$(x^3-1)-x\,(x^2-1)=x^3-1-x^3+x=x-1$$

Bậc của $x-1$ là 1, bậc của $x^2-1$ là 2. Thế là dừng được rồi.

| Đem chia | cho | Được | Còn dư |
| --- | --- | --- | --- |
| $17$ | $5$ | $3$ lần | $2$ |
| $x^3-1$ | $x^2-1$ | $x$ lần | $x-1$ |
| $x^2-1$ | $x-1$ | $x+1$ lần | $0$ |

![Hình 3. Phép chia thứ nhất, mỗi lũy thừa một cột. Lũy thừa cao nhất mất đi, phần còn lại có bậc thấp hơn công thức chia.](figs/03-vi.svg)

Nếu công thức chia bắt đầu bằng $2x^2$ thì ta phải chia cho 2, và trong một trường thì chia được. Vì thế cách này dùng được trên mọi trường, và bao giờ cũng có lúc xong, vì sau mỗi bước bậc lại giảm.

Cũng hai tấm thẻ ấy, Oliver có thể ra một kết quả khác không? Giả sử $a=qb+r$ mà cũng có $a=q'b+r'$. Khi đó $(q-q')\,b=r'-r$. Nhân hai công thức thì bậc cộng lại, vì trong một trường, tích hai hệ số cao nhất không thể bằng 0. Vậy nếu $q$ khác $q'$ thì vế trái có bậc ít nhất bằng bậc của $b$, trong khi vế phải có bậc thấp hơn. Vậy $q=q'$, kéo theo $r=r'$.

## Phần chung của hai tấm thẻ

Hãy nhìn lại phép chia thứ nhất từ phía một mảnh. Mảnh nào có trong cả $x^3-1$ lẫn $x^2-1$ thì cũng có trong $x-1$, vì $x-1$ được ghép từ chính hai công thức ấy. Ngược lại, mảnh nào có trong $x^2-1$ và $x-1$ thì có trong $x^3-1=x\,(x^2-1)+(x-1)$. Thế nên cặp trên và cặp dưới có chung đúng những mảnh như nhau, mà cặp dưới thì nhỏ hơn.

Phép chia thứ hai có phần dư 0. Công thức nào cũng là nhân tử của 0, vì nhân với 0 thì được 0. Cặp $x-1$ và 0 do đó có chung đúng những mảnh của $x-1$, và mảnh chung lớn nhất của hai tấm thẻ là $x-1$. Đây là **ước chung lớn nhất** của chúng: nhân tử chung có bậc cao nhất, với hệ số cao nhất bằng 1. (Giả sử tấm cuối cùng trước số 0 là $2x-2$ thì ta chia cho 2.)

"Phép này mang tên Euclid," giáo sư nói. Con mèo ngẩng đầu lên, rồi lại gục xuống ngủ.

![Hình 4. Ba cặp có chung đúng những mảnh như nhau. Phần dư của mỗi phép chia bước sang cặp sau, cho đến khi còn 0.](figs/04-vi.svg)

::: {.verse}
**Mười bảy chia năm**

| Chia năm, mười bảy còn hai,
| Số hai bé quá, chia hoài chẳng ra.
| Bậc cao gạch trước cho qua,
| Bậc dư đã thấp thì ta phải dừng.
| Chia xong chẳng sót thì mừng:
| Thẻ chia là mảnh vốn từng nằm trong.
:::

Phép chia thứ nhất còn cho một dòng mà Alice định tẩy đi, vì tưởng chỉ là nháp:

$$x-1=1\cdot(x^3-1)+(-x)\cdot(x^2-1)$$

"Để lại đấy," bà họa viên nói, và chép dòng ấy lên cổ tay áo. Dòng này cho thấy ước chung lớn nhất là một **tổ hợp** của hai tấm thẻ: mỗi tấm nhân với một công thức nào đó, rồi cộng lại. Nếu hai tấm không có mảnh nào chung thì tấm cuối cùng trước số 0 là một con số. Chia cho chính số ấy thì được 1, vậy số 1 cũng là một tổ hợp như thế. Đến mục 5.5, bà sẽ dùng điều này để cắt một cỗ máy.

## Thế một con số là đủ

Muốn tìm phần dư khi chia cho $x-2$ thì gần như chẳng phải chia. Lại lấy $x^3-1$:

$$x^3-1=(x^2+2x+4)(x-2)+7$$

Bây giờ cho $x$ bằng 2. Ngoặc $x-2$ bằng 0, nên cả tích bằng 0, chỉ còn lại 7. Mà $2^3-1$ đúng là 7. Cũng theo cách ấy, phần dư khi chia cho $x-c$ luôn là giá trị tại $c$. Vậy $x-c$ là một nhân tử khi và chỉ khi giá trị tại $c$ bằng 0, và khi đó $c$ gọi là một **nghiệm**. Tại 1 giá trị là $1-1=0$, và ta gặp lại mảnh $x-1$.

![Hình 5. Đường cong của x³ − 1. Độ cao tại 2 chính là phần dư khi chia cho x − 2, còn tại 1 thì đường cong cắt trục ngang.](figs/05-vi.svg)

## Tấm thẻ ghi bút đỏ

Tấm tiếp theo ghi $x^2+1$. Oliver muốn cắt tấm này trên trường các phân số. Công thức bậc 2 chỉ có thể tách thành hai nhân tử bậc 1, mà mỗi nhân tử bậc 1 kéo theo một nghiệm: $ax+b$ bằng 0 tại $-b/a$. Nhưng bình phương của một phân số không bao giờ âm, nên $c^2+1$ ít nhất cũng bằng 1, không thể bằng 0. Không có nghiệm thì không cắt được. Một công thức có bậc từ 1 trở lên mà không viết được thành tích của hai công thức bậc thấp hơn thì gọi là **bất khả quy**. "KHÔNG CẮT ĐƯỢC", Oliver ghi lên thẻ bằng bút chì đỏ.

Rồi Alice cầm tấm thẻ sang kệ của chiếc đồng hồ năm giờ.

| Giờ $c$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $c^2$ | $0$ | $1$ | $4$ | $4$ | $1$ |
| $c^2+1$ | $1$ | $2$ | $0$ | $0$ | $2$ |

![Hình 6. Chiếc đồng hồ năm giờ. Bên ngoài mỗi giờ ghi giá trị của x² + 1 tại giờ ấy, và có hai giờ cho số 0.](figs/06-vi.svg)

Giờ 2 và giờ 3 là hai nghiệm. Vậy $x-2$ và $x-3$ là hai nhân tử, mà trên đồng hồ này thì đó chính là $x+3$ và $x+2$. Thử lại: $(x+2)(x+3)=x^2+5x+6$, ở đây 5 là 0 còn 6 là 1. Tấm thẻ rời ra làm hai ngay trong tay Alice. Oliver cầm bút đỏ viết thêm "Ở ĐẰNG KIA" bên dưới dòng chữ của mình, kèm một mũi tên chỉ về phía kệ phân số.

Vậy cắt được hay không còn tùy trường. Tấm thẻ $x^4-1$ cũng thế. Trên các phân số, tấm này có ba mảnh. Trên đồng hồ năm giờ thì có bốn, vì mảnh $x^2+1$ lại tách đôi. (Ở đó $x+1$ cũng là $x-4$.)

![Hình 7. Công thức x⁴ − 1 được cắt đến cùng, trên các phân số và trên đồng hồ năm giờ.](figs/07-vi.svg)

Có một chỗ phải cẩn thận. Thẻ không có nghiệm thì không cắt được, điều ấy chỉ đúng với bậc 2 và bậc 3, vì khi ấy cắt kiểu gì cũng ra một nhân tử bậc 1. Tấm $x^4+2x^2+1$ không có nghiệm nào trong các phân số, vậy mà vẫn bằng $(x^2+1)(x^2+1)$.

Ngăn kéo được sắp theo cách này. Mỗi công thức bậc từ 1 trở lên là một con số nhân với những mảnh bất khả quy có hệ số cao nhất bằng 1. Ai cắt thì cũng ra đúng những mảnh ấy, chỉ có thứ tự là có thể khác. Điều này ta tạm tin. Chứng minh nằm ở mục 5.1 của sách toán, và phải dùng đến dòng chữ trên cổ tay áo.

## Con đường đã đi

![Hình 8. Từ danh sách trên tấm thẻ đến những mảnh cuối cùng.](figs/08-vi.svg)

Công thức chia được như số, vì mỗi bước lại bỏ được lũy thừa cao nhất. Mảnh chung, nghiệm và những mảnh cuối cùng đều từ đó mà ra.

::: {.verse}
**Bút chì đỏ**

| "Không sao cắt được", cậu ghi,
| Thẻ sang kệ khác tức thì tách đôi.
| Hai lần hai, một nữa thôi,
| Kim về đúng số 0 ngồi nghỉ ngơi.
| Cắt hay không cắt, bạn ơi,
| Còn tùy thẻ đứng ở nơi kệ nào.
:::

Bà họa viên đẩy ngăn kéo vào, và bên phòng nồi hơi có thứ gì rơi xuống đánh phịch một tiếng nhẹ. Rồi bà đặt lên bàn một cỗ máy nhỏ có hai mặt số, trước máy để một tấm thẻ có chữ $x$. Từ nãy đến giờ ta mới chỉ thế các con số vào chỗ $x$. Nếu thả cả cỗ máy vào đó thì sao?

## Bí mật toán học

> **Phép chia có dư.** Cho trường $F$ và hai đa thức $a$, $b$ trên $F$, với $b\neq0$. Có đúng một cặp $q$, $r$ sao cho $a=qb+r$, trong đó $r=0$ hoặc $\deg r<\deg b$.
>
> **Nghiệm.** Phần dư khi chia $a$ cho $x-c$ là $a(c)$. Vậy $x-c$ là ước của $a$ khi và chỉ khi $a(c)=0$.
>
> **Ước chung lớn nhất.** Nếu $a$ và $b$ không cùng bằng 0 thì cứ chia liên tiếp, rồi lấy phần dư cuối cùng khác 0 chia cho hệ số cao nhất của nó, ta được ước chung lớn nhất $d$ của chúng. Có hai đa thức $s$, $t$ sao cho $d=sa+tb$. Khi $d=1$, ta nói $a$ và $b$ nguyên tố cùng nhau.
>
> **Nhân tử bất khả quy.** Trên một trường, mỗi đa thức bậc ít nhất 1 là tích của một số với những nhân tử bất khả quy có hệ số cao nhất bằng 1. Các nhân tử ấy là duy nhất, không kể thứ tự.

Ký hiệu $\deg r$ là bậc của $r$. Một đa thức là ước của $a$ nếu đem chia $a$ cho đa thức ấy thì không còn dư. Đa thức 0 không có bậc, nên trong khung phải nhắc riêng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Đa thức | Tấm thẻ với danh sách hệ số, không phải các giá trị | Thế được cả những thứ không phải là số |
| Phần dư | 17 còn dư 2, $x^3-1$ còn dư $x-1$ | Đưa một câu hỏi về câu hỏi nhỏ hơn |
| Nghiệm | Đường cong cắt trục ngang | Tìm nhân tử mà không cần chia |
| Ước chung lớn nhất | Những cặp thẻ nhỏ dần | Biết hai công thức có gì chung |
| Tổ hợp $sa+tb$ | Dòng chữ trên cổ tay áo | Cắt một cỗ máy ở mục 5.5 |
| Bất khả quy | Tấm thẻ ghi bút đỏ, kèm tên trường | Biết lúc nào không cắt thêm được nữa |

## Thử nghĩ xem

1. Chia $x^5-3x^3+x+2$ cho $x^2-1$.
2. Trên đồng hồ hai giờ, $x^3+x+1$ có bất khả quy không?
3. Trên đồng hồ hai giờ, $x^2+1$ là tích của hai nhân tử bậc 1. Đó là những nhân tử nào?

::: {.answers}
**Lời giải.** 1. Bớt đi $x^3$ lần $x^2-1$ thì còn $-2x^3+x+2$. Bớt đi $-2x$ lần $x^2-1$ thì còn $-x+2$, bậc là 1. Vậy thương là $x^3-2x$, phần dư là $-x+2$. 2. Có. Tại 0 giá trị là 1, tại 1 giá trị là $1+1+1=3$, tức là 1 trên đồng hồ này. Không có nghiệm, và với bậc 3 thì thế là đủ. 3. Tại 1 giá trị là $1+1=0$, nên $x-1$ là một nhân tử, mà ở đây $-1$ cũng là 1. Tích là $(x+1)(x+1)=x^2+2x+1=x^2+1$, vì 2 là 0.
:::

## Ghi chú lịch sử

**Lấy đi từ chỗ trống, năm mười chín tuổi.** Al-Samawal lớn lên ở Baghdad và bắt đầu học toán nghiêm túc khi khoảng mười ba tuổi. Mười tám tuổi, ông đã đọc gần hết sách toán tìm được thời ấy, và mười chín tuổi thì viết một cuốn sách về đại số, nhan đề *al-Bahir fi'l-jabr*, có thể dịch là "Cuốn sách rực rỡ về đại số". Trong sách ông chỉ cách cộng, trừ, nhân và chia các đa thức, kể cả với những lũy thừa như $x^{-1}$. Khi chia, có lúc phải bớt nhiều hơn số đang có. Quy tắc của ông nói rằng lấy một phần dương từ một lũy thừa còn trống thì được chính số ấy, nhưng âm. Ông còn là thầy thuốc, và có mấy vị vua chúa từng là người bệnh của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ibn Yahya al-Maghribi Al-Samawal", MacTutor History of Mathematics Archive.*
