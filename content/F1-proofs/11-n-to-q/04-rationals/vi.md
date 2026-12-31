---
title: Nửa giá vé
form: 2
quote: "Vé 0 đồng cho 0 người à? Tôi tra sổ rồi. Chưa bán tấm nào như thế."
by: "Ông soát vé của tuyến xe điện mới"
---

"Một đồng một chuyến, trẻ em nửa vé," ông soát vé nói. Oliver giơ đồng xu của mình lên và xin trả một nửa. Ông soát vé nhìn đồng xu, rồi nhìn cái kìm bấm nhỏ trong tay, thứ kìm chỉ bấm được những lỗ tròn gọn ghẽ trên vé chứ không cắt được gì khác.

Con phố cũng chẳng giúp được gì. Một nửa của $1$ phải lớn hơn $0$ và nhỏ hơn $1$, mà giữa hai nhà ấy chẳng có nhà nào. Gấp đôi $0$ thì được $0$. Gấp đôi $1$ thì được $2$. Mà lúc này đang là sáng thứ Năm, chuyến đầu tiên của tuyến xe điện mới, và phía sau hai bạn là cả một hàng người.

Cô bé Alice kéo tay áo Oliver rồi đặt đồng xu của cậu lên quầy, trả cho cả hai người. Ông soát vé nghĩ một lúc, rồi ghi lên vé: *1 đồng cho 2 trẻ em.*

Vậy là hai bạn đã tìm ra một nửa mà không phải cắt thứ gì, có phải không?

## Một đồng cho hai người, ba đồng cho sáu người

Đứng sau hai bạn là cả ngôi trường làng, sáu bạn nhỏ với ba đồng xu. Trường nhận một tấm vé ghi *3 đồng cho 6 trẻ em*, thế là cãi nhau ngay. Một cậu bé bảo rằng $3$ và $6$ lớn hơn $1$ và $2$, nên trường cậu đã phải trả nhiều hơn.

![Hình 1. Hai tấm vé. Ở nhóm nào cũng vậy, cứ hai bạn nhỏ là một đồng xu.](figs/01-vi.svg)

Tính cả nhóm thì đúng là thế. Nhưng tấm biển nói về giá vé của một bạn nhỏ. Ba nhóm, mỗi nhóm hai bạn cầm một đồng, gộp lại là sáu bạn với ba đồng. Vậy mỗi bạn trong trường trả đúng bằng Oliver và Alice. Tất cả những tấm vé sau có chung một giá:

| Số trẻ em | 2 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|
| Số đồng xu | 1 | 2 | 3 | 4 | 5 |

Ta viết $(a,b)$ cho tấm vé *a đồng cho b trẻ em*. Làm sao biết hai tấm vé có cùng giá, khi ta chưa biết chia? Hôm thứ Tư, họ đã đưa hai trang sổ về cùng một món nợ. Lần này họ đưa hai tấm vé về cùng một số trẻ em, việc mà ở trường gọi là quy đồng mẫu số. Lấy $(2,5)$ và $(1,2)$, rồi cho mười bạn nhỏ lên xe. Với tấm vé thứ nhất, mười bạn là hai nhóm năm người, và phải trả $2\cdot2=4$ đồng. Với tấm thứ hai, mười bạn là năm nhóm hai người, và phải trả $1\cdot5=5$ đồng. Vậy hai giá khác nhau, và $(2,5)$ rẻ hơn.

Với $(a,b)$ và $(c,d)$, ta cho $b\cdot d$ bạn nhỏ lên xe. Các bạn trả $a\cdot d$ đồng theo tấm thứ nhất và $b\cdot c$ đồng theo tấm thứ hai. Phép thử là thế này:

> $(a,b)$ và $(c,d)$ có cùng giá nếu $a\cdot d=b\cdot c$.

Với hai tấm vé của chúng ta, $1\cdot6=2\cdot3$. Đây lại là bản thiết kế hôm thứ Tư, chỉ có phép nhân đứng vào chỗ của phép cộng. Và con số lại là cả một lớp, là tất cả những tấm vé có giá ấy gộp chung. Ta viết $\frac12$ cho lớp của $(1,2)$, và cũng viết $\frac36$, vì đó vẫn là lớp ấy. Số được làm ra theo cách này là một **số hữu tỉ**. Ở trường, ta nói $\frac12$ và $\frac36$ là hai phân số bằng nhau. Trong truyện này, **phân số** nghĩa là cả lớp ấy, nên $\frac12$ và $\frac36$ là hai cách viết của cùng một số. Số ở trên là **tử số**, số ở dưới là **mẫu số**. Nếu vẽ thành chấm trên giấy kẻ ô, những tấm vé cùng giá nằm trên một tia xuất phát từ góc giấy.

![Hình 2. Mỗi chấm là một tấm vé, số trẻ em thì sang phải, số đồng xu thì lên trên. Tấm vé (3, 6) nằm cách góc 6 bước sang phải và 3 bước lên trên. Những tấm vé cùng giá nằm trên một tia.](figs/02-vi.svg)

## Tấm vé cho không ai cả

Oliver tự điền một tấm vé: *0 đồng cho 0 trẻ em*. Cậu nghĩ rằng ghi thế là thật thà, và chẳng hại gì ai.

Ông soát vé đem thử với $(1,2)$. Ông được $0\cdot2=0\cdot1$, tức là cùng giá. Ông thử với $(1,3)$ và được $0\cdot3=0\cdot1$. Lại cùng giá. Ông thử với tấm vé của một bà cụ đã trả năm đồng cho một mình mình. Vẫn cùng giá.

::: {.verse}
**Không đồng, không khách**

| Vé này không khách, không tiền,
| Giá nào đem thử cũng liền bằng nhau.
| Đắt hay rẻ, trước hay sau,
| Vé nào cũng hóa một màu thế thôi.
|
| Còn đâu là giá, trời ơi!
| Ông cầm lên ngắm, xé đôi, lắc đầu:
| "Muốn đi, xin nhớ một câu:
| Vé nào cũng phải, trước sau, có người!"
:::

"Cùng giá" phải truyền đi được, nếu không thì chẳng có lớp nào cả. Nhưng nếu $(1,2)$ cùng giá với $(0,0)$, và $(0,0)$ cùng giá với $(1,3)$, thì $(1,2)$ sẽ phải cùng giá với $(1,3)$. Mà $1\cdot3$ không bằng $2\cdot1$. Chỉ một tấm vé hỏng là đủ dán mọi giá vé vào làm một. Trên hình, tấm vé ấy ngồi ở góc giấy, nơi mọi tia cùng xuất phát.

![Hình 3. Tấm vé 0 cho 0 nằm ở góc. Tia nào cũng xuất phát từ đó, nên tấm vé này sẽ thuộc về mọi giá.](figs/03-vi.svg)

Còn *5 đồng cho 0 trẻ em* thì sao? Tấm này không cùng giá với tấm vé tốt nào, nhưng nó cũng chẳng phải là một giá vé. Nó không cho biết một bạn nhỏ trả bao nhiêu, vì dù có bao nhiêu nhóm như thế lên xe thì trên xe vẫn không có bạn nào. Mà nó còn kéo tấm vé hỏng trở lại. Cộng giá $(5,0)$ với chính nó theo quy tắc tốt ở phần sau thì được đúng $(0,0)$. Vì thế, mẫu số của một tấm vé không bao giờ là $0$. Còn tử số thì được phép là $0$, vì $(0,2)$ là một chuyến miễn phí cho hai người, và đó cũng là một giá như những giá khác.

## Một chuyến đi, hai chuyến xe

Chuyến xe đầu chỉ chạy tới bờ ao. Từ đó có chuyến thứ hai chạy tiếp ra ga, với giá riêng: *1 đồng cho 3 trẻ em*. Đi cả hai chặng thì một bạn nhỏ trả bao nhiêu?

Oliver cộng theo cách dễ nghĩ ra nhất: $1+1$ đồng cho $2+3$ trẻ em, vậy là $\frac25$. Alice nhờ cậu ghi số ấy lên bảng, bên cạnh giá vé tới bờ ao. Hai đồng cho năm người thì rẻ hơn một đồng cho hai người, ta vừa thấy đấy thôi. Đi cả hai chặng mà lại rẻ hơn đi chặng đầu.

Còn một chuyện nữa. Cho chặng đầu, trường làng có một tấm vé khác, chẳng hạn $(2,4)$. Với tấm ấy, cách của Oliver cho $2+1$ đồng cho $4+3$ trẻ em.

| Vé tới bờ ao | Vé ra ga | Cách của Oliver |
|---|---|---|
| $(1,2)$ | $(1,3)$ | $(2,5)$ |
| $(2,4)$ | $(1,3)$ | $(3,7)$ |

$(2,5)$ có cùng giá với $(3,7)$ không? Ta có $2\cdot7=14$ và $5\cdot3=15$, nên không. Vẫn hai giá vé ấy mà ra hai kết quả. Vậy cách của Oliver không phải là tổng của hai giá vé, vì nó còn tùy vào tờ giấy. (Nó có trả lời một câu hỏi khác: nếu hai bạn đi chuyến này và ba bạn khác đi chuyến kia, thì năm bạn đã trả hai đồng.)

Cách tốt là cho cùng những bạn ấy đi cả hai chuyến. Sáu bạn trả $3$ đồng tới bờ ao, rồi $2$ đồng từ đó ra ga. Vậy là $5$ đồng cho $6$ trẻ em.

$$\frac12+\frac13=\frac{1\cdot3+2\cdot1}{2\cdot3}=\frac56$$

![Hình 4. Vẫn sáu bạn nhỏ ấy đi cả hai chuyến xe. Các bạn trả 3 đồng, rồi 2 đồng.](figs/04-vi.svg)

Bây giờ hãy chìa ra tấm $(2,4)$. Khi đó mười hai bạn lên xe, trả $2\cdot3=6$ đồng rồi $4\cdot1=4$ đồng. Ta được $(10,12)$, cùng giá với $(5,6)$, vì $10\cdot6=12\cdot5$. Với tấm vé nào khác cũng vậy. Nếu nhân cả tử số lẫn mẫu số trên vé với $k$, thì tổng cũng gấp $k$ lần số đồng xu cho gấp $k$ lần số trẻ em. Chứng minh cho mọi cặp nằm trong phần bí mật.

![Hình 5. Cách của Oliver cho hai chỗ khác nhau, và cả hai đều nằm bên trái 1/2. Cách tốt cho một chỗ.](figs/05-vi.svg)

## Phép nhân, và tấm vé lật ngược

Phép nhân hiện ra khi một giá nối vào sau một giá khác. Tiệm cá bán $2$ con cá lấy $3$ đồng. Xe điện lấy $1$ đồng cho $2$ trẻ em. Một chuyến xe đáng giá mấy con cá? Sáu bạn nhỏ cần $3$ đồng, mà $3$ đồng là $2$ con cá. Vậy là $2$ con cá cho $6$ trẻ em: tử số nhân tử số, mẫu số nhân mẫu số.

$$\frac23\cdot\frac12=\frac{2\cdot1}{3\cdot2}=\frac26$$

Bây giờ hãy lật ngược tấm vé của Oliver. *2 trẻ em cho 1 đồng* cho biết một đồng xu chở được mấy bạn. Ta lại nối hai giá với nhau. Một đồng chở được hai bạn, mà hai bạn ấy thì cần một đồng. Vậy một đồng vẫn ra một đồng, và tích phải là $1$. Quy tắc cũng cho đúng như thế: $\frac12\cdot\frac21=\frac22=1$. Cũng vậy, mỗi phân số $\frac ab$ khác $0$ có một tấm vé lật ngược $\frac ba$, ở trường gọi là số **nghịch đảo**, và tích của hai số là $1$. Chuyến đi miễn phí thì không có vé lật ngược, vì khi đó mẫu số sẽ là $0$.

Các số nguyên vẫn còn đủ. Ba đồng cho mỗi bạn là giá vé $\frac31$, và ta viết nó là $3$. Vậy $\frac21$ chính là số $2$ cũ, và câu hỏi buổi sáng đã có câu trả lời. Hai lần $\frac12$ là $\frac21\cdot\frac12=\frac22=1$, nên $\frac12$ là một nửa của $1$.

## Tấm vé ở giữa

Trên đường về, Oliver muốn biết ngay sau $\frac12$ là giá vé nào. Cậu đề nghị $\frac23$, rồi thấy Alice đang mỉm cười.

Với sáu bạn nhỏ, hai giá ấy là $3$ đồng và $4$ đồng, giữa chúng không có số nguyên nào. Nhưng với mười hai bạn thì đó là $6$ đồng và $8$ đồng, và $7$ nằm ở giữa. Vậy $\frac7{12}$ là một giá vé nằm giữa hai giá kia. Lần nào cũng làm được như thế. Hãy đưa hai giá khác nhau về cùng một số trẻ em, rồi gấp đôi số trẻ em ấy. Khi đó hai số đồng xu cách nhau ít nhất hai đồng, và ở giữa còn chỗ cho một số nữa.

![Hình 6. Giữa 1/2 và 2/3 có một tấm vé ở giữa. Giữa 1/2 và tấm ấy, tức là 14/24 ở đường dưới cùng, lại có một tấm nữa.](figs/06-vi.svg)

Vậy không có phân số nào đứng ngay sau $\frac12$. Cũng không có phân số nhỏ nhất lớn hơn $0$, vì số nằm chính giữa $0$ và phân số ấy sẽ còn nhỏ hơn. Trên con phố, nhà nào cũng có nhà kế tiếp. Trong các phân số thì không số nào có.

## Con đường đã đi

![Hình 7. Cái gì dựa trên cái gì. Phân số dựa trên các cặp số nguyên, kể cả những món nợ, và trên điều kiện mẫu số khác 0.](figs/07-vi.svg)

Cả ngày hôm ấy Euclid ngồi trên nóc xe mà không có vé. Đến bến cuối, ông soát vé đưa cho chú một tấm, *0 đồng cho 1 con mèo*, rồi bấm lỗ.

Ở đó có một người đang đo đất cho tuyến đường sắt mới. Người ấy bảo sẽ đặt một thanh tà vẹt dưới mỗi phân số, ngoài ra không đặt ở đâu nữa. Oliver nhìn dọc theo hàng cọc. Giữa hai cọc nào cũng còn một cọc khác, và cậu không thấy một khe hở nào. Đặt một thanh ray lên đó thì có vững không?

## Bí mật toán học

> Với các cặp số nguyên có số thứ hai khác $0$, cho $(a,b)\sim(c,d)$ nghĩa là $ad=bc$. Đây là một quan hệ tương đương. Lớp của $(a,b)$ là **số hữu tỉ** $\frac ab$, và tập tất cả các số hữu tỉ là $\mathbb Q$. Các phép tính
>
> $\frac ab+\frac cd=\frac{ad+bc}{bd}$ và $\frac ab\cdot\frac cd=\frac{ac}{bd}$
>
> xác định tốt. Nếu $\frac ab\ne0$ thì $\frac ab\cdot\frac ba=1$.
>
> **Thứ tự.** Nếu $b>0$ và $d>0$ thì $\frac ab\le\frac cd$ nghĩa là $ad\le bc$.
>
> **Ở giữa.** Nếu $x<y$ thì $x<\frac{x+y}2<y$.
>
> **Phân số tối giản.** Mỗi số hữu tỉ có đúng một cặp $(a,b)$ với $b>0$ và $\gcd(a,b)=1$.

Cách đọc các ký hiệu: trong $ad$, dấu nhân được bỏ đi. $\gcd(a,b)$ là số lớn nhất mà cả hai số đều chia hết cho nó, như ở Chương 8. Trên xe điện không có giá nào nhỏ hơn $0$, nhưng các quy tắc ấy dùng được cho mọi cặp số nguyên, nên các số trong một cặp cũng có thể là nợ: $\frac{-1}2$ và $\frac1{-2}$ là cùng một phân số, vì $(-1)\cdot(-2)=2\cdot1$.

Vì sao phép cộng xác định tốt? Cho $(a,b)\sim(p,q)$, tức là $aq=bp$. Ta so sánh $(ad+bc)\cdot qd$ với $bd\cdot(pd+qc)$. Số thứ nhất là $aq\cdot d^2+bq\cdot cd$, số thứ hai là $bp\cdot d^2+bq\cdot cd$. Chúng bằng nhau, vì $aq=bp$. Với tấm vé kia, mọi việc cũng như vậy.

Vì sao "cùng giá" truyền đi được, tức là có tính bắc cầu? Cho $ad=bc$ và $cf=de$. Khi đó $adf=bcf=bde$, nên $d\cdot(af-be)=0$. Tích của các số nguyên chỉ bằng $0$ khi có một thừa số bằng $0$. Vì $d\ne0$ nên $af=be$. Ở đây ta lại thấy tấm vé $(0,0)$ sẽ gây ra chuyện gì. Còn $(5,0)+(5,0)$ thì bằng $(5\cdot0+0\cdot5,\ 0\cdot0)=(0,0)$.

Riêng câu về phân số tối giản thì ở đây ta tạm tin. Chứng minh dựa vào Chương 8, và nằm trong Mục 11.4 của cuốn cẩm nang.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân số là một lớp | 1 cho 2, 3 cho 6 | Có một nửa mà không phải cắt |
| Hai tích chéo | Cùng một số trẻ em | So sánh mà không cần chia |
| Mẫu số khác $0$ | Tấm vé ở góc giấy | Giữ cho các giá vé khác nhau |
| Phép cộng tốt | Vẫn sáu bạn ấy đi cả hai chuyến | Cộng giá vé, không cộng tờ giấy |
| Tấm vé lật ngược | 2 trẻ em cho 1 đồng | Giải $2x=1$ |
| Tấm vé ở giữa | Gấp đôi số trẻ em | Biết rằng không có phân số kế tiếp |

## Thử nghĩ xem

1. Với một bạn nhỏ, giá nào rẻ hơn: $3$ đồng cho $7$ trẻ em hay $4$ đồng cho $9$ trẻ em?
2. Tính $\frac12+\frac14$ theo quy tắc. Sau đó tính lại với $(2,4)$ thay cho $(1,2)$. Kết quả có phải là cùng một phân số không?
3. Hãy tìm một phân số nằm giữa $\frac25$ và $\frac37$.

::: {.answers}
**Lời giải.** 1. Cho $63$ bạn nhỏ lên xe. Các bạn trả $3\cdot9=27$ đồng hoặc $4\cdot7=28$ đồng. Vậy $3$ đồng cho $7$ rẻ hơn. 2. Cách thứ nhất cho $\frac{1\cdot4+2\cdot1}{2\cdot4}=\frac68$. Cách thứ hai cho $\frac{2\cdot4+4\cdot1}{4\cdot4}=\frac{12}{16}$. Đó là cùng một phân số, vì $6\cdot16=96=8\cdot12$. Cả hai đều là $\frac34$. 3. Với $70$ bạn nhỏ, hai giá là $28$ và $30$ đồng, nên $\frac{29}{70}$ nằm ở giữa. Còn những số khác, chẳng hạn $\frac5{12}$, vì $2\cdot12<5\cdot5$ và $5\cdot7<12\cdot3$.
:::

## Ghi chú lịch sử

**Bánh mì cho mười người.** Khoảng năm 1650 trước Công nguyên, người ghi chép Ahmes chép lại một cuộn giấy cói khi ấy đã cổ hơn chừng 200 năm. Ngày nay nó được gọi là cuộn giấy cói Rhind. Cuộn giấy dài khoảng sáu mét, có 87 bài toán, trong đó 81 bài dùng tới phân số. Trong sáu bài đầu, người ta chia 1, 2, 6, 7, 8 và 9 ổ bánh cho 10 người. Người Ai Cập có ký hiệu cho $\frac23$ và cho những phân số có số $1$ ở trên. Các phân số khác họ viết thành tổng của những phân số khác nhau thuộc loại này, chẳng hạn hai lần $\frac15$ được viết là $\frac13+\frac1{15}$. Trong cuộn giấy có một bảng ghi số gấp đôi của $\frac1n$ với mỗi số lẻ $n$ từ 5 đến 101.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Egyptian mathematics" và "Mathematics in Egyptian papyri", MacTutor History of Mathematics, Đại học St Andrews.*
