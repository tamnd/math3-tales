---
title: Mảnh đất biến thành hình bình hành
form: 2
quote: "Hai cạnh tôi đo đúng cả. Còn cỏ đi đâu mất thì không phải việc của tôi."
by: "Một trong mười một cây thước của bác đo đất"
---

Bác đo đất có mười một cây thước, và bác từng giận nhau với cả mười một cây. Bác sống ngoài thị trấn, trong căn nhà nhỏ có lúa mì vây ba mặt. Bản đồ treo kín tường, có tấm cũ đến mức vài con sông trên đó nay đã chảy lối khác. Bác chẳng giấu nghề, cũng chẳng khoe chữ. Bác chỉ có một nghề: người ta hỏi ruộng nhà mình rộng bao nhiêu, bác đo rồi trả lời.

Hôm cô bé Alice và cậu bạn Oliver đến chơi, trên bàn bác có hai tấm bản đồ, cùng vẽ một mảnh vườn, chính là vườn nhà bác. Ở tấm thứ nhất, mảnh vườn là hình vuông. Ở tấm thứ hai, mảnh vườn vừa đi qua một cánh cổng của giáo sư Abel và nghiêng hẳn đi, như người ghé tai nghe trộm sau cửa. Hồi còn vuông, vườn gieo vừa hết một bao hạt cỏ.

"Bây giờ thì cần mấy bao?" bác đo đất hỏi. "Bác đo kiểu gì cũng thấy còn sót một cái góc."

## Hai bản đồ của một mảnh vườn

Cánh cổng dời mọi điểm của mảnh đất sang chỗ mới. Riêng góc vườn nơi hai bờ gặp nhau thì đứng yên. Đó là điểm $(0,0)$, gọi là gốc tọa độ. Đường thẳng đi qua cổng vẫn là đường thẳng, những bước đều nhau vẫn đều nhau. Vì vậy chỉ cần biết hai cạnh của hình vuông đi về đâu là biết cả cánh cổng.

![Hình 1. Mảnh vườn trước và sau khi qua cổng. Cạnh xanh đi tới (3, 1), cạnh cam đi tới (1, 2).](figs/01-vi.svg)

Lấy cạnh hình vuông làm đơn vị. Qua cổng rồi, cạnh thứ nhất chạy sang đông ba đơn vị, lên bắc một đơn vị. Cạnh thứ hai chạy sang đông một, lên bắc hai. Viết mỗi cạnh thành một cột rồi đặt hai cột cạnh nhau, ta được ma trận của cánh cổng:

$$A=\begin{pmatrix}3&1\\1&2\end{pmatrix}$$

| Góc vườn | Trước khi qua cổng | Sau khi qua cổng |
|---|---:|---:|
| Gốc tọa độ | (0, 0) | (0, 0) |
| Đầu cạnh thứ nhất | (1, 0) | (3, 1) |
| Đầu cạnh thứ hai | (0, 1) | (1, 2) |
| Góc đối diện | (1, 1) | (4, 3) |

Điều bác đo đất muốn biết đã có tên. Độ lớn của **định thức**, viết là $\det A$, cho biết qua cổng thì diện tích gấp lên mấy lần. Việc của chúng ta là đi tìm số đó.

Oliver đo hai cạnh, được khoảng $3{,}16$ và $2{,}24$ đơn vị. Diện tích hình chữ nhật bằng cạnh này nhân cạnh kia, nên cậu nhân luôn, ra $7{,}07$, rồi ra cửa hàng vác về bảy bao hạt. Gieo kín vườn từ bờ này sang bờ kia, vẫn còn thừa hai bao. Oliver ngồi lên hai bao ấy mà nghĩ.

## Cái khung đổ bẹp

Bác đo đất không cãi. Bác lấy bốn thanh gỗ, hai thanh dài $2$, hai thanh dài $5$, nối bằng bản lề thành một khung chữ nhật. Trong khung có mười ô cỏ vuông, và mèo Euclid vào nằm ngay lên đó. Bác đẩy cho cái khung nghiêng đi. Rồi bác buông tay.

![Hình 2. Một cái khung ở ba tư thế. Các thanh gỗ vẫn dài như cũ, còn diện tích bên trong là 10, rồi 6, rồi 0.](figs/02-vi.svg)

Không thanh gỗ nào ngắn đi, vậy mà ruộng đã hết sạch. Mảnh ruộng nghiêng có cạnh dài y như mảnh ruộng thẳng, nhưng thấp hơn, mà diện tích thì bằng đáy nhân chiều cao. Hai bao hạt thừa của Oliver là từ đó mà ra. Biết độ dài các cạnh thì chưa đủ, còn phải biết mảnh ruộng nghiêng đến đâu.

::: {.verse}
**Con mèo trong khung gỗ**

| Khung gỗ nằm trên cỏ,
| Mười ô vuông bên trong.
| Mèo bước vào, nằm xuống,
| Đuôi cuộn thành một vòng.
|
| Khung nghiêng sang một phía,
| Chỉ còn sáu ô thôi.
| Gỗ vẫn dài như trước,
| Mà mèo chật chỗ rồi.
|
| Khung đổ, nằm bẹp dí,
| Một ô cũng chẳng còn.
| "Gỗ chỉ khai dài ngắn,"
| Mèo kêu, giọng héo hon.
:::

## Mười hai trừ bảy

Giờ đến mảnh vườn nghiêng. Bác đo đất vẽ một khung chữ nhật thẳng thớm vừa khít quanh vườn, rộng $4$, cao $3$. Khung thì dễ tính: $12$ ô vuông. Phần nằm trong khung mà ngoài vườn chia được thành mấy hình tam giác và hai ô vuông. Diện tích tam giác bằng nửa đáy nhân chiều cao.

![Hình 3. Khung có 12 ô vuông. Sáu mảnh nhạt cộng lại là 7, nên mảnh vườn còn 5.](figs/03-vi.svg)

| Mảnh nằm ngoài vườn | Số mảnh | Diện tích một mảnh | Cộng lại |
|---|---:|---:|---:|
| Tam giác rộng 3, cao 1 | 2 | 1,5 | 3 |
| Tam giác rộng 1, cao 2 | 2 | 1 | 2 |
| Ô vuông ở góc khung | 2 | 1 | 2 |
| **Tổng** | | | **7** |

Vậy mảnh vườn rộng $12-7=5$ ô vuông. Bác đo đất cần đúng năm bao hạt.

Chẳng ai muốn cứ gặp một cánh cổng lại lấy kéo ra cắt giấy, nên ta làm lại một lần bằng chữ. Gọi hai cạnh là $(a,c)$ và $(b,d)$. Khung có diện tích $(a+b)(c+d)=ac+ad+bc+bd$. Hai tam giác lớn cộng lại lấy đi $ac$, hai tam giác kia lấy đi $bd$, hai góc khung lấy đi $2bc$. Thế là hết $ac$ và $bd$, chỉ còn $ad+bc-2bc$:

$$\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.$$

Nhân theo đường chéo đi xuống, nhân theo đường chéo kia, rồi trừ. Với mảnh vườn: $3\times2-1\times1=5$. Không cần thước, không cần đo góc, chỉ cần bốn số trong ma trận. Cách cắt khung này dùng được khi hai cạnh nằm như trong Hình 3. Vì sao công thức vẫn đúng với mọi vị trí khác, truyện sau sẽ nói.

Con số ấy không chỉ dành cho mảnh vườn. Cho một đồng cỏ sáu ô vuông đi qua cổng, ta được sáu mảnh nghiêng giống hệt nhau, vì những bước đều nhau vẫn đều nhau.

![Hình 4. Đồng cỏ 6 ô vuông thành 6 mảnh như nhau, mỗi mảnh rộng 5 ô, nên diện tích mới là 30.](figs/04-vi.svg)

Ô vuông nào cũng thành năm, dù nằm ở đâu. Thế nên cả cánh cổng chỉ cần một con số. Bác đo đất viết con số lên cột cổng và từ đó khỏi phải ra đo nữa. Cái ao tròn thì không ghép được từ những ô vuông nguyên vẹn. Vậy mà ao cũng tuân theo con số này, và truyện 7.8 sẽ giải thích vì sao.

## Mảnh vườn ở mặt sau tấm bản đồ

Cánh cổng tiếp theo là một tấm gương. Tấm gương đổi trái thành phải, ngoài ra không đụng vào gì:

$$B=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad \det B=(-1)\times1-0\times0=-1$$

Vườn gì mà rộng âm một ô! Oliver nhấc cả tấm bản đồ lên tìm. Nhưng mảnh vườn vẫn nằm đó, rộng y như trước. Diện tích chỉ là độ lớn của con số: $|\det B|=1$. Dấu trừ kể một chuyện khác.

Hãy đứng ở gốc tọa độ, nhìn dọc cạnh thứ nhất, rồi quay theo đường ngắn hơn cho đến khi nhìn dọc cạnh thứ hai. Nếu phải quay sang trái, định thức dương. Nếu phải quay sang phải, định thức âm. Điều đó gọi là **chiều quay** của mảnh đất. Áp tấm bản đồ lên cửa kính rồi nhìn từ mặt sau, ta thấy chiều quay đã đổi: con đường nào cũng dài như cũ, nhưng chỗ rẽ trái nào cũng thành rẽ phải.

![Hình 5. Cạnh thứ nhất nằm yên, cạnh thứ hai quay. Diện tích giảm về 0 khi khung bẹp xuống, sau đó định thức mang dấu âm.](figs/05-vi.svg)

Cái khung cho thấy vì sao phải có dấu trừ. Ta quay thanh gỗ thứ hai sang trái, xa dần. Diện tích tăng cho đến khi khung đứng thẳng, rồi giảm về $0$, lúc khung bẹp xuống. Quay tiếp thì khung lại mở ra, nhưng ở phía bên kia. Diện tích đi theo độ cao của thanh gỗ thứ hai so với đường thẳng chứa thanh thứ nhất. Khi thanh gỗ sang phía bên kia đường thẳng ấy, độ cao thành độ sâu, và độ sâu thì ta ghi bằng số âm.

## Mảnh vườn không có bên trong

Cánh cổng thứ ba có hai cột $(1,2)$ và $(2,4)$. Cột sau gấp đôi cột trước, nên hai cạnh nằm trên cùng một đường thẳng. Hình vuông bị ép thành một đoạn thẳng.

![Hình 6. Hình vuông bị ép xuống một đường thẳng. Hai điểm được đánh dấu rơi vào cùng một chỗ.](figs/06-vi.svg)

$$\det\begin{pmatrix}1&2\\2&4\end{pmatrix}=1\times4-2\times2=0$$

Oliver hỏi cánh cổng nào biến đoạn thẳng ấy trở lại thành hình vuông. Không có cánh cổng nào như thế. Điểm $(2,0)$ cách gốc hai bước dọc cạnh thứ nhất, nên rơi vào $2\,(1,2)=(2,4)$. Điểm $(0,1)$ là đầu cạnh thứ hai, và cũng rơi vào $(2,4)$. Người đứng ở $(2,4)$ không thể biết mình đã từ đâu tới, nên cũng không biết đường mà về. Cánh cổng có định thức bằng $0$ thì không đảo ngược được.

| Định thức | Cánh cổng làm gì với mảnh đất |
|---:|---|
| 5 | Diện tích gấp 5, giữ nguyên chiều quay |
| 0,5 | Diện tích còn một nửa, giữ nguyên chiều quay |
| 1 | Giữ nguyên diện tích và chiều quay, nhưng hình dạng có thể khác |
| −1 | Giữ nguyên diện tích, đổi chiều quay |
| −3 | Diện tích gấp 3, đổi chiều quay |
| 0 | Không còn diện tích, và không có đường về |

## Ruộng méo và nhà kho nghiêng

Ruộng thật ít khi là hình bình hành. Nhưng tam giác là nửa hình bình hành, mà ruộng nào có bờ thẳng thì cũng cắt được thành tam giác. Bác đo đất có một thửa với bốn góc $(0,0)$, $(4,1)$, $(5,4)$ và $(1,5)$.

![Hình 7. Cắt từ góc này sang góc kia được hai tam giác. Mỗi tam giác là nửa hình bình hành.](figs/07-vi.svg)

| Tam giác | Hai cạnh xuất phát từ (0, 0) | Định thức | Một nửa |
|---|---|---:|---:|
| Dưới | (4, 1) và (5, 4) | 11 | 5,5 |
| Trên | (5, 4) và (1, 5) | 21 | 10,5 |
| **Cả thửa** | | | **16** |

Bác đọc tọa độ bốn góc trên bản đồ, nhân, trừ, chia đôi, thế là có diện tích. Mười một cây thước vẫn nằm nguyên trong ngăn kéo.

Trong không gian cũng vậy. Ba mũi tên dựng nên một cái hộp nghiêng. Xếp ba mũi tên thành ba cột của một ma trận, định thức của ma trận ấy là thể tích cái hộp, cũng kèm theo dấu. Dấu bây giờ cho biết ba mũi tên, theo đúng thứ tự, xòe ra như ngón cái, ngón trỏ, ngón giữa của bàn tay phải hay của bàn tay trái. Nhà kho của bác đo đất có nền rộng $4$ ô vuông và cao $1{,}5$, nên thể tích là $6$. Kho có nghiêng, nhưng mái chỉ trượt ngang mà vẫn cao như cũ. Cái khung gỗ thì khác: khung càng nghiêng càng thấp. Lên bốn chiều thì không ai vẽ nổi cái hộp, nhưng định thức vẫn là thể tích của hộp.

![Hình 8. Nhà kho nghiêng, nhưng thể tích vẫn bằng diện tích nền nhân chiều cao.](figs/08-vi.svg)

## Con đường đã đi

![Hình 9. Từ hai cạnh của mảnh vườn đến những điều con số cho biết.](figs/09-vi.svg)

Bác đo đất mang hai bao hạt trả lại cửa hàng. Trên tường phòng bác, ngay dưới tấm bản đồ cũ nhất, có ai đó viết bằng bút chì:

::: {.verse}
**Hai bờ chung một góc**

| Hai bờ một góc đi ra,
| Viết thành hai cột, đó là vườn ta.
| Nhân xuôi, nhân ngược, tính qua,
| Lấy xuôi trừ ngược, ấy là số đo.
| Âm thì vườn lật, đừng lo,
| Rộng y như cũ, chỉ do đổi chiều.
| Số 0 mới thật tiêu điều:
| Hai bờ trùng lối, còn nhiêu đất trồng?
:::

Còn một điều làm bác băn khoăn. Mảnh vườn thì bác cắt ra từ khung giấy được, nhưng trong không gian chẳng ai cắt giấy kiểu ấy, nói gì đến bốn chiều. Hẳn phải có vài điều luật mà cách đo ruộng đất nào ngay thẳng cũng tuân theo, bất kể có bao nhiêu cạnh. Ít nhất cần mấy điều? Bác đã sơn ba điều lên tấm bảng ngoài sân. Truyện sau bắt đầu từ tấm bảng ấy.

## Bí mật toán học

> **Định thức của ma trận $2\times2$.** $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$.
>
> **Diện tích.** Hình bình hành có hai cạnh $\mathbf u=(a,c)$ và $\mathbf v=(b,d)$ có diện tích $|ad-bc|$. Tam giác có hai cạnh ấy có diện tích $\tfrac12|ad-bc|$.
>
> **Dấu.** Định thức dương nếu đường quay ngắn từ $\mathbf u$ đến $\mathbf v$ là quay sang trái, âm nếu là quay sang phải, và bằng $0$ nếu $\mathbf u$ và $\mathbf v$ nằm trên cùng một đường thẳng.
>
> **Thể tích.** Nếu ma trận $A$ cỡ $3\times3$ có các cột $\mathbf u,\mathbf v,\mathbf w$ thì $\det A=\mathbf u\cdot(\mathbf v\times\mathbf w)$, và hình hộp có ba cạnh ấy có thể tích $|\det A|$.

Hai vạch trong $|ad-bc|$ là giá trị tuyệt đối: chỉ lấy độ lớn, bỏ dấu. Chữ đậm là mũi tên, tức là vector. Ở dòng cuối, $\mathbf v\times\mathbf w$ là tích có hướng của truyện 1.6: một mũi tên vuông góc với mặt đáy của hình hộp, dài đúng bằng diện tích mặt đáy. Dấu chấm là tích vô hướng của truyện 1.4, ở đây nhân diện tích ấy với chiều cao.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định thức | Một ô vườn thành năm ô | Biết diện tích mới của mọi mảnh đất |
| Độ nghiêng | Cái khung đổ bẹp quanh con mèo | Thấy vì sao biết độ dài các cạnh là chưa đủ |
| $ad-bc$ | Khung chữ nhật bỏ đi sáu mảnh ngoài | Tính diện tích từ bốn con số |
| Dấu | Tấm bản đồ nhìn từ mặt sau | Biết trái phải có bị đổi chỗ không |
| Số 0 | Hình vuông ép thành đoạn thẳng | Biết là không có đường về |
| Một nửa | Thửa ruộng cắt từ góc sang góc | Tính diện tích từ tọa độ các góc |

## Thử nghĩ xem

1. Bác đo đất viết hai cạnh vườn theo thứ tự ngược lại: $(1,2)$ trước, $(3,1)$ sau. Định thức đổi thế nào? Mảnh vườn thì sao?
2. Một cánh cổng có định thức bằng $1$. Hình vuông đi qua đó có nhất thiết vẫn là hình vuông không?
3. Trong Hình 2, khung đã đổ bẹp. Vì sao chỉ nhìn khung bẹp thì không ai biết trước đó diện tích là $10$ hay $6$?

::: {.answers}
**Lời giải.** 1. Định thức thành $1\times1-3\times2=-5$. Mảnh vườn vẫn là mảnh vườn ấy. Chỉ có điều bây giờ đi từ cạnh thứ nhất sang cạnh thứ hai phải quay sang phải. 2. Không. Cánh cổng có hai cột $(2,0)$ và $(0,\tfrac12)$ cho ra một hình chữ nhật dài và thấp, diện tích vẫn là $1$. Con số cho biết diện tích, không cho biết hình dạng. 3. Các thanh gỗ lúc nào cũng dài như nhau, mà khung bẹp thì không giữ lại dấu vết gì về chiều cao. Nhiều mảnh ruộng khác nhau cùng đổ thành một khung bẹp, nên nhìn khung bẹp thì không biết trước đó là mảnh nào.
:::

## Ghi chú lịch sử

**Cái tên.** Năm 1801, Carl Friedrich Gauss đặt tên *determinans* cho con số $bb-ac$, vì nhiều tính chất quan trọng của một loại công thức tùy thuộc vào số này. Trong tiếng Latinh, từ ấy chỉ cái quyết định. Ngày 30 tháng 11 năm 1812, Augustin-Louis Cauchy trình bày ở Paris một công trình trong đó từ này lần đầu mang nghĩa như ngày nay. Ông viết rằng ông giữ lại cái tên của Gauss vì nó giúp phát biểu kết quả dễ dàng hơn. Tên tiếng Việt cũng có chữ "định". Định thức trong truyện này đúng là quyết định một việc: cánh cổng có đảo ngược được hay không.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)", MacTutor.*

**Thửa ruộng thiếu mất một cạnh.** Đền thờ thần Horus ở Edfu, Ai Cập, có những dòng chữ khắc ghi lại các thửa ruộng mà vua Ptolemy XI ban cho các tư tế, khoảng 100 năm trước Công nguyên. Người ghi chép có một quy tắc cho ruộng bốn cạnh, và dùng luôn cho ruộng tam giác, coi cạnh thứ tư là "không có gì". Có thửa được ghi là "không có gì với 5, và 17 với 17". Quy tắc ấy lấy nửa tổng của mỗi cặp cạnh đối diện rồi nhân hai số với nhau, ra $42{,}5$. Diện tích đúng là khoảng $42{,}04$. Cũng như Oliver, họ chỉ dùng độ dài các cạnh.

*Nguồn: J. Gow, "A Short History of Greek Mathematics", 1884, trang 130 đến 132. Hai diện tích do chúng tôi tự tính.*
