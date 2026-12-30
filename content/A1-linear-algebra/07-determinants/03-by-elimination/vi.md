---
title: Đẩy cho đơn giản rồi mới đo
form: 2
---

Kho thóc ấy do một ông không ưa góc vuông vẽ kiểu, và người thợ xây đã không dám hỏi vì sao. Chẳng bức tường nào đứng thẳng. Muốn mở cửa phải đẩy ngược lên dốc. Có quả bóng vừa đặt xuống nền đã tự lăn đi, và từ hôm đó chưa ai thấy lại. Ông chủ kho chỉ cần biết một điều. Đến mùa gặt, kho chứa được mấy xe thóc?

Mỗi xe thóc đầy đúng một mét khối. Vậy phải tính thể tích, và bác đo đất chui vào góc thấp nhất của kho. Ba cạnh bắt đầu từ góc ấy. Mỗi cạnh bác ghi thành ba con số: đi về phía đông bao nhiêu, về phía bắc bao nhiêu, lên cao bao nhiêu.

![Hình 1. Kho thóc và ba cạnh bắt đầu từ góc thấp nhất.](figs/01-vi.svg)

Viết ba cạnh thành ba hàng, ta được một ma trận. Thể tích của kho là độ lớn của **định thức**:

$$A=\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix},\qquad \det A=\ ?$$

Lần này các cạnh nằm theo hàng chứ không theo cột. Hai cách viết cho cùng một số. Lý do nằm ở truyện 7.4, còn ở đây ta viết theo hàng chỉ vì tính với hàng thuận tay hơn.

## Thử với một mảnh ruộng trước

Oliver đi tìm một công thức cho những cái hộp nghiêng, có đủ chín con số. Cô bé Alice thì lật mặt sau tờ giấy và bắt đầu từ thứ nhỏ hơn: một mảnh ruộng có hai cạnh $(2,1)$ và $(1,3)$. Không cạnh nào nằm ngang, nên nhìn vào chưa đọc ngay được diện tích.

Cô không đo mảnh ruộng. Cô đẩy cho mảnh ruộng đổi hình. Khi một cạnh trượt theo phương của cạnh kia, chiều cao vẫn giữ nguyên, nên diện tích cũng giữ nguyên. Nói bằng số, đẩy là cộng vào một hàng một bội của hàng khác. Cô lấy hàng thứ hai trừ đi một nửa hàng thứ nhất:

$$(1,3)-\tfrac12\,(2,1)=(0;\ 2{,}5)$$

Cạnh thứ hai đã đứng thẳng. Rồi cô đẩy cạnh thứ nhất dọc theo cạnh thứ hai cho đến khi cạnh ấy nằm ngang và thành $(2,0)$.

![Hình 2. Hai lần đẩy biến mảnh ruộng thành hình chữ nhật. Diện tích lúc nào cũng bằng 5.](figs/02-vi.svg)

Mảnh ruộng giờ là một hình chữ nhật dài $2$, cao $2{,}5$, diện tích $5$. Đẩy làm đổi hình dạng mà không làm đổi diện tích, nên mảnh ruộng xiên lúc đầu cũng có diện tích $5$. Toàn bộ kế hoạch chỉ có thế: đừng đo cái khó. Hãy biến đổi bằng những bước giữ nguyên thể tích, cho đến khi còn lại một thứ dễ đo.

## Bậc thang

Kho thóc có ba cạnh, nhưng vẫn đẩy được như vậy. Cho một cạnh trượt theo phương của một trong hai cạnh kia, mái kho vẫn cách nền như cũ, nên thể tích không đổi. Ta chọn những lần đẩy tạo ra số $0$ ở phía dưới đường chéo chính. Đó là **phép khử Gauss**, chính là cách giải hệ phương trình ở truyện 2.2.

![Hình 3. Ba lần đẩy. Mỗi lần được thêm một số 0, và cả bốn ma trận cùng một thể tích.](figs/03-vi.svg)

Ở ma trận cuối, phía dưới đường chéo chính chỉ còn số $0$. Các số $2$, $1$, $2$ đi xuống như những bậc thang. Ma trận như thế gọi là **ma trận tam giác**, và định thức thì đọc được ngay. Cứ nhân các bậc thang với nhau:

$$\det A=2\times1\times2=4$$

Nhưng ở góc trên của ma trận vẫn còn mấy số $1$. Sao lại được phép bỏ qua chúng? Vì chúng cũng đẩy đi được. Hàng cuối là $(0,0,2)$. Lấy mỗi hàng trên trừ đi một nửa hàng này, cột cuối sẽ sạch hết phía trên bậc thang mà các số khác vẫn y nguyên. Sau đó hàng thứ hai dọn cột thứ hai cũng theo cách ấy. Cuối cùng còn lại một cái hộp đứng thẳng, ba cạnh dài $2$, $1$ và $2$.

![Hình 4. Cái kho xiên và cái hộp thẳng có được sau khi đẩy. Cả hai đều chứa 4 xe thóc.](figs/04-vi.svg)

Nhìn hình thì cái kho to hơn cái hộp nhiều. Kho dài hơn thật, nhưng lại mỏng như một hàng rào: hai bức tường rộng nhất chỉ cách nhau chừng một phần ba mét. Hình vẽ cho thấy ngay chiều dài mà giấu mất chỗ mỏng, thế nên tin vào các con số vẫn hơn.

Những lần đẩy sau cùng không chạm tới bậc thang nào, nên chẳng ai phải làm. Biết rằng có thể làm được là đủ.

Nếu một bậc thang bằng $0$ thì sao? Khi đó tích bằng $0$ và kho bẹp dí. Bậc ấy thiếu chiều cao, mà các hàng bên dưới cũng không bù cho được. Cả ba cạnh nằm trong một mặt phẳng, và không hạt thóc nào vào lọt.

## Mất nửa kho thóc

Ông chủ kho đến nghe kết quả, và Oliver muốn đưa ông xem một trang giấy thật gọn. Ở hàng thứ ba của kho, cậu thấy $(2,2,4)$. Cả ba đều là số chẵn, viết thế thật phí mực. Cậu ghi lại thành $(1,1,2)$, tính từ đầu hết sức cẩn thận, rồi đọc to thể tích. Bằng $2$.

Một giờ trước thể tích còn bằng $4$. Ông chủ kho tái mặt. Hai người được cử đi tìm chuột.

![Hình 5. Một cạnh ngắn đi một nửa thì kho chỉ còn chứa được một nửa.](figs/05-vi.svg)

::: {.verse}
**Ai ăn mất thóc?**

| Kho chứa bốn xe thóc,
| Trưa còn có hai xe.
| Người trèo lên nóc ngó,
| Người soi đèn dưới khe.
|
| "Chuột đấy!" một người bảo.
| "Kho thủng!" một người la.
| Oliver đỏ mặt,
| Gãi đầu rồi thú ra:
|
| "Cháu chia đôi một hàng
| Cho con số đẹp thôi."
| "Thì viết số hai ấy
| Ra ngoài cửa, cháu ơi!"
:::

Mỗi hàng là một cạnh của kho. Một cạnh ngắn đi một nửa thì thể tích mất một nửa. Như thế không có nghĩa là cấm làm bước ấy. Bước ấy có giá, và cái giá phải được ghi lại. Đáng lẽ Oliver phải viết thừa số $2$ ra phía trước:

$$\det\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix}=2\det\begin{pmatrix}2&1&1\\4&3&3\\1&1&2\end{pmatrix}=2\times2=4$$

Khi giải hệ phương trình, ta chia đôi một hàng lúc nào cũng được, vì nghiệm không đổi. Ở đây ta không tìm nghiệm. Ta tìm thể tích, nên bước nào cũng có giá.

| Bước làm | Định thức thế nào | Vì sao |
|---|---|---|
| Cộng vào một hàng một bội của hàng khác | Giữ nguyên | Kho bị đẩy nghiêng, chiều cao như cũ |
| Đổi chỗ hai hàng | Đổi dấu | Ba cạnh được gọi tên theo thứ tự khác |
| Nhân một hàng với $c$ | Được nhân với $c$ | Một cạnh dài gấp $c$ lần |

## Cái kho không chịu bắt đầu

Ông không ưa góc vuông còn xây một kho thứ hai. Cạnh đầu tiên của kho này chẳng đi về phía đông chút nào:

$$B=\begin{pmatrix}0&2&1\\1&1&1\\2&0&3\end{pmatrix}$$

Bậc thang đầu tiên là $0$. Không bội nào của hàng thứ nhất tạo được số $0$ ở bên dưới, vì $0$ nhân với số nào cũng bằng $0$. Oliver sắp kết luận là kho này bẹp. Nhưng số $0$ ấy chỉ đứng sai chỗ. Hàng thứ hai bắt đầu bằng số $1$, vậy cứ để hàng thứ hai lên trước. Đó là bước thứ hai trong bảng, và phải trả giá bằng một dấu trừ.

![Hình 6. Hai hàng đầu đổi chỗ và dấu đổi theo. Sau đó chỉ cần hai lần đẩy là có bậc thang.](figs/06-vi.svg)

Các bậc thang là $1$, $2$ và $2$. Tích của chúng bằng $4$, tính cả giá của lần đổi chỗ thì $\det B=-4$. Kho chứa $4$ xe thóc. Dấu trừ chỉ cho biết ba cạnh đã được ghi theo thứ tự của bàn tay trái: ngón cái, ngón trỏ, ngón giữa.

Cũng có khi đổi chỗ chẳng ích gì. Nếu từ bậc thang trở xuống cả cột toàn số $0$ thì không có hàng nào để đưa lên. Khi ấy kho bẹp thật, và định thức bằng $0$.

## Cuộc đua

Không đẩy cũng tính được. Có một công thức cộng và trừ các tích, giống như $ad-bc$ của mảnh ruộng. Với kho có ba cạnh, công thức ấy gồm $6$ tích. Với $n$ cạnh thì có $n!=1\times2\times\dots\times n$ tích. Alice và giáo sư cho hai cách chạy đua, ít nhất là trên giấy.

| Cỡ ma trận | Số tích trong công thức dài | Số phép tính khi khử |
|---:|---:|---:|
| 3 | 6 | 15 |
| 5 | 120 | 74 |
| 10 | $3\,628\,800$ | 624 |
| 20 | $2\,432\,902\,008\,176\,640\,000$ | 5149 |

![Hình 7. Mỗi vạch trên thang số lớn gấp một nghìn lần vạch trước.](figs/07-vi.svg)

Với kho thóc này, công thức dài thắng. Đến cỡ $5$ thì đã thua. Đến cỡ $20$, một máy tính làm được một tỷ phép nhân mỗi giây sẽ phải chạy công thức ấy suốt $77$ năm. Phép khử cần khoảng $\tfrac23n^3$ phép tính khi ma trận lớn, và ở đây chỉ mất chưa tới một cái chớp mắt. Với ma trận toàn con số, máy tính ngày nay thường tìm định thức bằng cách này.

Nhưng máy cũng phải cẩn thận khi đọc đáp số. Lấy một cái máy ép $100$ phương, mỗi phương chỉ còn một phần mười. Định thức khi ấy là $0{,}1^{100}$, sau dấu phẩy có chín mươi chín số $0$ rồi mới đến một chữ số khác. Trông như bằng $0$, vậy mà chẳng có gì bẹp cả, vì ta kéo mỗi phương dài ra gấp mười là được như cũ. Định thức nhỏ không có nghĩa là sắp bẹp. Có thể chỉ vì đơn vị đo quá lớn, hoặc vì có quá nhiều phương. Chỉ khi định thức đúng bằng $0$ thì mới hết đường quay lại.

## Con đường đã đi

![Hình 8. Từ các cạnh đến thể tích. Chỉ phải đổi chỗ khi một bậc thang bằng 0.](figs/08-vi.svg)

Ông chủ kho đặt may bao cho bốn xe thóc. Trên cửa kho có một số $2$ sơn thật to mà chẳng ai muốn xóa. Alice ghim ngay bên cạnh bài hướng dẫn:

::: {.verse}
**Xuống thang**

| Viết ba cạnh xuống ba hàng,
| Số nằm phía dưới nhẹ nhàng xóa đi.
| Đẩy hàng chẳng mất hạt gì,
| Đổi hai hàng, dấu tức thì đổi theo.
| Chia đôi hàng, thóc bay vèo,
| Số hai phải giữ, chớ gieo mất rồi.
| Xong xuôi còn bậc thang thôi,
| Nhân từng bậc một, đến hồi ra kho.
| Gặp không một bậc thì lo:
| Kho đà bẹp dí, chỗ cho chuột nằm!
:::

Giáo sư đã thắng cuộc đua nhờ phép khử, nhưng ông cứ nhìn mãi cột đầu của cái bảng. Sáu tích ấy ở đâu ra, và sao lại đúng sáu? Ông bảo chuyện này tùy ở ai ngồi ghế nào, tốt nhất là mời vài vị khách đến ăn tối.

## Bí mật toán học

> **Ma trận tam giác.** Nếu mọi phần tử nằm dưới đường chéo chính của $U$ đều bằng $0$ thì $\det U=u_{11}u_{22}\cdots u_{nn}$. Điều đó cũng đúng khi mọi phần tử nằm trên đường chéo chính đều bằng $0$.
>
> **Các phép biến đổi hàng.** Cộng vào một hàng một bội của hàng khác thì định thức không đổi. Đổi chỗ hai hàng thì định thức đổi dấu. Nhân một hàng với $c$ thì định thức được nhân với $c$.
>
> **Tính định thức bằng phép khử.** Giả sử $s$ lần đổi chỗ hai hàng và một số lần đẩy biến $A$ thành ma trận tam giác $U$. Khi đó $\det A=(-1)^s\,u_{11}u_{22}\cdots u_{nn}$.
>
> **Số phép tính.** Với ma trận $n\times n$ cỡ lớn, cách này cần khoảng $\tfrac23n^3$ phép tính.

Số $u_{22}$ nằm ở hàng $2$, cột $2$. Các số $u_{11},u_{22},\dots$ làm thành đường chéo chính, tức là những bậc thang của ta. Dấu $(-1)^s$ bằng $+1$ nếu số lần đổi chỗ $s$ là số chẵn, bằng $-1$ nếu $s$ lẻ. Nếu từ bậc thang trở xuống cả cột toàn số $0$ thì bậc ấy bằng $0$, và $\det A$ cũng bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đẩy | Kho bớt nghiêng mà vẫn chứa chừng ấy | Tạo số 0 mà thể tích vẫn nguyên |
| Ma trận tam giác | Các con số xếp thành bậc thang | Đọc định thức bằng một phép nhân |
| Thừa số của một hàng | Số 2 sơn trên cửa kho | Giữ lại phần bị bước làm gọn lấy đi |
| Đổi chỗ | Hàng thứ hai lên trước | Bắt đầu được dù bậc đầu tiên bằng 0 |
| Phép khử | Cái kho xiên thành cái hộp thẳng | Tính nhanh định thức của ma trận lớn |
| Định thức nhỏ | Một trăm phương, mỗi phương còn một phần mười | Không nhầm một số nhỏ với cái kho bẹp |

## Thử nghĩ xem

1. Một ma trận có các hàng $(3,5,7)$, $(0,2,9)$ và $(0,0,4)$. Định thức bằng bao nhiêu, và các số $5$, $7$, $9$ có ảnh hưởng gì không?
2. Một cái kho có ba cạnh $(1,2,3)$, $(2,4,6)$ và $(5,1,1)$. Hãy tìm thể tích chỉ bằng một lần đẩy.
3. Oliver tính định thức của $\begin{pmatrix}1&2\\3&4\end{pmatrix}$. Cậu nhân hàng thứ hai với $2$, rồi đẩy một lần, và được $-4$. Cậu đã quên gì, và đáp số đúng là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Định thức bằng $3\times2\times4=24$. Các số $5$, $7$, $9$ không ảnh hưởng gì, vì có thể đẩy chúng đi mà không chạm tới bậc thang. 2. Lấy hàng thứ hai trừ đi hai lần hàng thứ nhất, hàng thứ hai thành $(0,0,0)$. Một cạnh dài bằng $0$ thì thể tích bằng $0$. Hai cạnh đầu vốn nằm trên cùng một đường thẳng. 3. Cậu quên cái giá của bước đầu. Con số của cậu có độ lớn gấp đôi, vậy định thức là $-4:2=-2$. Thử lại: $1\times4-2\times3=-2$.
:::

## Ghi chú lịch sử

**Những que tính trên bàn.** Sách *Cửu chương toán thuật* của Trung Hoa có một chương nói về cách tính với những bảng số hình vuông. Chương này giải mười tám bài toán, bài lớn nhất có sáu phương trình với sáu ẩn. Các số của mỗi phương trình xếp thành một cột. Người ta lấy cột này trừ đi bội của cột kia cho đến khi chỉ còn một tam giác số, và dùng cả số âm trên đường đi. Sách dùng tam giác ấy để tìm ẩn chứ không để tính thể tích, nhưng các bước thì đúng là các bước của Alice.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Nine Chapters on the Mathematical Art", MacTutor.*

**Lời dặn trong sách hướng dẫn của máy.** NumPy là một thư viện chương trình được nhiều nhà khoa học sử dụng. Sách hướng dẫn ghi rằng định thức được tính bằng phân tích $LU$, tức là phép khử có ghi lại từng bước. Với ma trận có hai hàng $(1,2)$ và $(3,4)$, sách in đáp số $-2.0$ kèm lời dặn rằng kết quả có thể hơi khác. Máy tính làm tròn số, và không phải máy nào cũng làm tròn như nhau. Với định thức rất nhỏ hoặc rất lớn, NumPy có một lệnh thứ hai, trả về dấu và lôgarit của độ lớn. Nhờ vậy một trăm phương còn một phần mười không bị đọc nhầm thành số $0$.

*Nguồn: Sách hướng dẫn NumPy, bản 2.5, các mục "numpy.linalg.det" và "numpy.linalg.slogdet".*
