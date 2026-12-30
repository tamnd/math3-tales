---
title: Những con số có đường và ngõ
form: 2
quote: "Tôi đi khắp vùng đồi này đã ba mươi năm, chưa thấy ai ở trong một phép cộng."
by: "Bác đưa thư, lúc trả lại gói quà"
---

Gói quà bị trả về lần thứ ba, và lần này thì đã rỉ nước.

Trong gói là một lọ keo dán gạch, quà sinh nhật bác Rennagrun gửi cho chị gái. Bà chị sống ở một ngôi làng mà chẳng ai có thì giờ nghĩ ra tên đường. Vì thế nhà nào cũng chỉ có số, và số nhà của bà được ghi trên nắp hộp: *2 + i*. Bác đưa thư đã thử cộng, đến chữ cái kia thì chịu. Phía dưới còn một dòng chữ nhỏ, và chính dòng ấy làm bác nổi giận: *Nếu tôi đi vắng, xin nhân với i.*

"Lúc nào chị ấy cũng đi vắng," bác Rennagrun buồn rầu nói. "Chị ấy có ba người bạn nhận quà hộ."

Cô bé Alice xoay gói quà cho keo chảy về phía bên kia. Một địa chỉ có dấu cộng ở giữa, đã thế lại còn phải đem nhân. Muốn giao được một lọ keo thì bác đưa thư phải mang theo loại số gì?

## Hai bước theo đường, một bước vào ngõ

Ở làng ấy, cái giếng nằm chính giữa và mang số $0$. Đường chạy từ tây sang đông, ngõ chạy từ nam lên bắc. Từ giếng, ta đi theo đường qua mấy ngã tư, rồi rẽ lên ngõ qua mấy ngã tư nữa. Mỗi bước trong ngõ, dân làng viết một chữ $i$. Vậy $2+i$ nghĩa là hai bước theo đường và một bước lên ngõ. Đi ngược lại thì dùng dấu trừ.

Một địa chỉ như thế, $a+bi$ với $a$ và $b$ nguyên, gọi là một **số nguyên Gauss**. Cộng nghĩa là đi tiếp. Còn dòng chữ nhỏ trên nắp hộp thì sao? Nhân với $i$ nghĩa là *quay một góc vuông* quanh giếng, về bên trái. Nhà $1$ ở ngoài đường quay đến nhà $i$ trong ngõ, và như thế là phải, vì $1\cdot i=i$. Còn nhà $i$ thì quay đến nhà $-1$.

![Hình 1. Ngôi làng với cái giếng ở giữa. Mỗi lần nhân với i, bác đưa thư quay thêm một góc vuông, từ nhà bà chị đến nhà ba người bạn rồi trở về nhà bà.](figs/01-vi.svg)

| Ngôi nhà | Quay thêm một góc vuông |
|---|---|
| $2+i$ | $(2+i)\cdot i=-1+2i$ |
| $-1+2i$ | $(-1+2i)\cdot i=-2-i$ |
| $-2-i$ | $(-2-i)\cdot i=1-2i$ |
| $1-2i$ | $(1-2i)\cdot i=2+i$ |

Quay hai lần thì được nửa vòng. Nửa vòng đưa $1$ đến $-1$. Vậy

$$i\cdot i=-1$$

Oliver từng nghe nói đây là một thứ ghê gớm lắm, một con số không hề tồn tại. Thế mà nó chỉ là chuyện quay người trong một ngôi làng. Với một quy tắc ấy, ta nhân được hai địa chỉ bất kỳ, giống như nhân hai dấu ngoặc ở trường, và hễ gặp $i\cdot i$ thì viết $-1$:

$$(2+i)(3+2i)=6+4i+3i+2\,i\cdot i=4+7i$$

Bác Rennagrun biết ngôi nhà ấy. Bác đánh xe có cái bánh vênh từng dừng ở đó: ba lần bước tiến hai lệch một, rồi quay một góc vuông và đi thêm hai lần nữa. Hóa ra bước đi kia vốn là một con số, còn chuyến xe là một phép nhân.

## Xe tốt nào cũng có một địa chỉ

Mỗi địa chỉ có một số nguyên bình thường đi kèm: bình phương khoảng cách từ nhà đến giếng. Theo định lý Pythagoras, số ấy là $a^2+b^2$. Người ta gọi đó là **chuẩn** của địa chỉ và viết $N(a+bi)$. Chuẩn của $2+i$ là $5$, chuẩn của $4+7i$ là $65$. Vì chuyến xe là một phép nhân, quy tắc nhân của truyện 6.3 giờ thành ra rất ngắn: *chuẩn của tích bằng tích các chuẩn.*

Một xe gạch là xe tốt đúng khi số viên gạch là chuẩn của một địa chỉ nào đó. Vậy ai biết các địa chỉ tách thành thừa số ra sao thì cũng hiểu được các xe gạch.

Và chúng tách ở những chỗ không ai ngờ. "Năm là số nguyên tố," Oliver nói. "Từ xưa đến nay năm vẫn là số nguyên tố." Ngoài đường thì đúng thế. Nhưng khi có thêm ngõ:

$$(2+i)(2-i)=4-2i+2i-i\cdot i=4+1=5$$

![Hình 2. Các bội của 2 + i là các góc của một lưới nghiêng. Mỗi viên gạch của lưới có diện tích 5. Nhà 5 nằm ở một góc lưới, còn nhà 3 thì không.](figs/02-vi.svg)

Số nguyên tố nào cũng vỡ ra như vậy sao? Nếu $3$ là tích của hai địa chỉ thì hai chuẩn nhân với nhau được $N(3)=9$. Có một cách chẳng mất công gì là $1\cdot9$. Chuẩn bằng $1$ chỉ có ở bốn nhà sát giếng: $1$, $i$, $-1$ và $-i$. Chúng gọi là các **đơn vị**, và nhân với một đơn vị chỉ là quay người. Ai cũng làm được, mà chẳng có gì vỡ cả. Muốn làm vỡ số $3$ thật sự thì hai chuẩn phải là $3\cdot3$, mà $3$ không phải là tổng của hai bình phương. Vậy $3$ vẫn nguyên một khối.

Một địa chỉ khác $0$, không phải đơn vị, và chỉ tách được theo cách chẳng mất công gì ấy, gọi là một **số nguyên tố Gauss**. Một địa chỉ và ba địa chỉ có được bằng cách quay nó coi như một số nguyên tố ở bốn vị trí.

| Số | Chuẩn | Trong làng |
|---|---:|---|
| $2$ | $4$ | $(1+i)(1-i)$, cùng một số nguyên tố hai lần, chỉ khác một lần quay |
| $3$ | $9$ | vẫn nguyên |
| $5$ | $25$ | $(2+i)(2-i)$ |
| $7$ | $49$ | vẫn nguyên |
| $13$ | $169$ | $(3+2i)(3-2i)$ |

## Số dư không bao giờ ở xa

Trông thì như ta chỉ viết lại chuyện cũ bằng chữ mới. Muốn được việc gì hơn, ta cần thêm một điều nữa. Các mảnh vỡ có thật là của riêng con số ấy không? Nếu $5$ còn vỡ được thành những số nguyên tố khác hẳn, thì từ các mảnh ta chẳng kết luận được gì. Ngoài đường, mỗi số chỉ có một cách phân tích ra thừa số nguyên tố. Lý do nằm ở Chương 1: ta chia được với số dư nhỏ hơn số chia, từ đó có thuật toán Euclid, rồi có mọi thứ còn lại.

Vậy có chia được $5+3i$ cho $2+i$ và lấy số dư không? Các bội của $2+i$ là các góc của lưới nghiêng. Nhà $5+3i$ không nằm ở góc nào, nhưng nằm trong một viên gạch nào đó, mà viên gạch thì có bốn góc. Hãy lấy góc gần nhất. Đó là $6+3i=3\,(2+i)$, và đoạn từ góc ấy đến nhà là số dư $-1$:

$$5+3i=3\,(2+i)+(-1)$$

![Hình 3. Nhà 5 + 3i trong lưới nghiêng. Góc gần nhất là 6 + 3i. Chỗ bất lợi nhất trong một viên gạch là chính giữa.](figs/03-vi.svg)

Góc gần nhất có thể ở xa đến đâu? Chỗ bất lợi nhất là chính giữa viên gạch. Từ đó đến góc nào cũng bằng nửa đường chéo. Nếu cạnh là $s$ thì bình phương của nửa đường chéo là $\left(\tfrac s2\right)^2+\left(\tfrac s2\right)^2=\tfrac{s^2}2$. Vậy chuẩn của số dư nhiều nhất bằng nửa chuẩn của số chia. Euclid chỉ cần có thế. Chia, lấy số dư làm số chia mới, rồi chia tiếp. Các chuẩn là những số nguyên không âm và mỗi lần một nhỏ đi, nên phải có lúc dừng, và số chia cuối cùng là ước chung lớn nhất.

Phần còn lại giống như ở Chương 1. Cho một số nguyên tố Gauss $\pi$ là ước của tích $\alpha\beta$ mà không phải là ước của $\alpha$. Khi đó $\pi$ và $\alpha$ chỉ có ước chung là các đơn vị, và đọc ngược các bước của Euclid, ta được $1=\mu\pi+\nu\alpha$ với hai địa chỉ $\mu$ và $\nu$. Nhân với $\beta$: $\beta=\mu\pi\beta+\nu\alpha\beta$. Cả hai số hạng đều có $\pi$, nên $\pi$ là ước của $\beta$. *Số nguyên tố là ước của một tích thì là ước của một trong các thừa số.* Nếu một số có hai cách phân tích thì mỗi số nguyên tố của cách này phải tìm thấy mình trong cách kia, và ta giản ước từng đôi một cho đến hết. Vậy chỉ có một cách phân tích, nếu không kể thứ tự và các lần quay.

## Ngôi làng có dãy nhà dài

Chẳng phải ở đâu cũng thế sao? Sau quả đồi có một ngôi làng mà ngõ dài hơn. Ở đó một bước trong ngõ là $w$, với $w\cdot w=-5$. Địa chỉ $a+bw$ có chuẩn $a^2+5b^2$, chuẩn vẫn nhân được với nhau, thế nhưng hãy nhìn nhà số $6$:

$$6=2\cdot3=(1+w)(1-w)$$

Bốn thừa số có chuẩn $4$, $9$, $6$ và $6$. Muốn làm vỡ một trong bốn số ấy thì cần một số có chuẩn $2$ hoặc $3$, mà $a^2+5b^2$ không bao giờ bằng $2$ hay $3$. Vậy không số nào vỡ. Ở đó chỉ có hai đơn vị là $1$ và $-1$, nên $1+w$ cũng chẳng phải là $2$ hay $3$ được quay đi. Nhà số $6$ có hai cách phân tích không chung nhau một thừa số nào.

![Hình 4. Những hình tròn bán kính 1 quanh các góc. Trong làng có dãy nhà vuông, chúng phủ kín mọi chỗ. Với dãy nhà dài thì ở giữa còn hở.](figs/04-vi.svg)

Hình vẽ cho thấy hỏng ở đâu. Khi chia cho $1$, số dư phải cách một góc nào đó chưa đến $1$. Trong ô vuông thì chỗ nào cũng được như vậy. Trong ô dài thì điểm chính giữa cách xa cả bốn góc, và Euclid đứng đó, không còn đường đi tiếp. Hóa ra chính viên gạch *vuông* đã cho ta cách phân tích duy nhất.

## Số mười ba gặp một tích

Bây giờ đến phần thưởng. Lấy một số nguyên tố $p$ chia cho $4$ dư $1$. Từ Chương 3 ta biết có một số $a$ sao cho $p$ là ước của $a^2+1$. Với $13$ thì $a=5$, vì $26=2\cdot13$. Ở truyện 6.1, đó là chỗ mở đầu của cả một câu chuyện dài với khách khứa và ghế ngồi. Ở làng này, đó là một tích:

$$26=5^2+1=(5+i)(5-i)$$

Số $13$ có phải là số nguyên tố Gauss không? Nếu phải thì $13$ là ước của một trong hai thừa số. Nhưng bội của $13$ có cả hai tọa độ đều là bội của $13$, mà trong $5+i$ và $5-i$ thì số bước trong ngõ là $1$ và $-1$. Vậy $13$ là ước của tích mà không phải là ước của thừa số nào. Số $13$ không phải là số nguyên tố Gauss, và vỡ thành hai mảnh, không mảnh nào là đơn vị. Chuẩn của hai mảnh nhân với nhau được $169$, nên mỗi mảnh có chuẩn $13$. Một mảnh $x+yi$ có chuẩn $13$ chính là hai sàn: $x^2+y^2=13$.

Trong lập luận này, số mười ba chỉ là một ví dụ. *Mỗi số nguyên tố dư $1$ là tổng của hai bình phương.* Đây là chứng minh thứ ba trong chương, sau những chiếc ghế và những cối xay gió, và là lần đầu tiên chính số nguyên tố tách ra ngay trong tay ta.

Từ đó cũng có danh sách đầy đủ các số nguyên tố Gauss: $1+i$, các số nguyên tố dư $3$, và với mỗi số nguyên tố dư $1$ thì có hai địa chỉ $x+yi$ và $x-yi$, tất cả đều kèm theo các lần quay.

![Hình 5. 316 số nguyên tố Gauss có chuẩn nhỏ hơn 400. Trên con đường và con ngõ đi qua giếng chỉ có những số nguyên tố dư 3, màu cam.](figs/05-vi.svg)

Chứng minh này còn chỉ cho ta chỗ cần tìm. Mảnh chung của $13$ và $5+i$ là ước chung lớn nhất của hai số ấy, và Euclid tìm ra rất nhanh. Đây là các bước cho số nguyên tố $1069$, một ước của $249^2+1$:

| Chia | cho | Số dư | Chuẩn của số dư |
|---|---|---|---:|
| $1069$ | $249+i$ | $73-4i$ | $5345$ |
| $249+i$ | $73-4i$ | $30+13i$ | $1069$ |
| $73-4i$ | $30+13i$ | $0$ | $0$ |

Vậy $1069=30^2+13^2$, chỉ sau ba phép chia. Vì mỗi lần chuẩn giảm ít nhất một nửa, một số nguyên tố có một trăm chữ số cũng chỉ cần vài trăm phép chia.

Và cách đếm ở truyện 6.3 cuối cùng cũng có lý do. Vì sao trên đường tròn của $65$ có mười sáu điểm? Một địa chỉ có chuẩn $65$ gồm một mảnh của $5$ và một mảnh của $13$. Mỗi bên có hai cách chọn, rồi có bốn lần quay.

![Hình 6. Từ mỗi số nguyên tố ta chọn một mảnh. Được bốn địa chỉ có chuẩn 65, và mỗi địa chỉ có bốn vị trí.](figs/06-vi.svg)

$2\cdot2\cdot4=16$. Vì cách phân tích là duy nhất nên hai cách chọn khác nhau không bao giờ cho cùng một ngôi nhà.

## Con đường đã đi

![Hình 7. Viên gạch vuông làm cho số dư nhỏ, và từ đó có mọi thứ còn lại.](figs/07-vi.svg)

Bác đưa thư mang gói quà đi lần thứ tư. Ở nhà $2+i$ không ai ra mở cửa. Bác nhân với $i$, hết sức cẩn thận, môi mấp máy, và ở nhà $-1+2i$ có một bà bạn nhận hộ phần keo còn lại. Trên đường về bác ngâm nga mấy câu, và Alice chép lại:

::: {.verse}
**Bác đưa thư quay**

| Kìa nhà số một bên đường,
| Quay sang một góc, i thường đợi ta.
| Quay thêm góc nữa, sẽ là
| Nhà âm một đứng hiền hòa mỉm cười.
|
| Số năm vững chãi hơn người,
| Vào trong ngõ hẹp, tách rời làm đôi.
| Số ba cài cửa mà ngồi,
| Vẫn nguyên như thuở núi đồi mới sinh.
:::

Chỉ có bác Rennagrun là chưa yên lòng. Những số nguyên tố vẫn nguyên một khối, bác nói, đúng là những xe hỏng của bác. Làng bảy người lại viết thư, lần này gửi kèm một chiếc bánh. Chẳng có con đường hay con ngõ nào xếp nổi bảy người lên hai sàn vuông. Chẳng lẽ bác không giúp được gì cho họ sao?

## Bí mật toán học

> **Định nghĩa.** **Số nguyên Gauss** là các số $a+bi$ với $a,b\in\mathbb Z$ và $i^2=-1$. **Chuẩn** là $N(a+bi)=(a+bi)(a-bi)=a^2+b^2$, và $N(\alpha\beta)=N(\alpha)N(\beta)$. Các **đơn vị** là $1,i,-1,-i$.
>
> **Phép chia có dư.** Với mọi $\alpha$ và $\beta\ne0$ tồn tại $\kappa$ và $\rho$ sao cho $\alpha=\kappa\beta+\rho$ và $N(\rho)\le\tfrac12N(\beta)$. Vì vậy mỗi số nguyên Gauss khác $0$ và không phải đơn vị là tích của những số nguyên tố Gauss, và cách phân tích là duy nhất nếu không kể thứ tự và các đơn vị.
>
> **Định lý (các số nguyên tố Gauss).** Không kể các đơn vị, chúng gồm $1+i$, các số nguyên tố $q\equiv3\pmod4$, và với mỗi số nguyên tố $p=a^2+b^2\equiv1\pmod4$ thì có hai số $a+bi$ và $a-bi$.
>
> **Cách tính.** Với số nguyên tố $p\equiv1\pmod4$, lấy một số $c$ không phải là thặng dư bậc hai modulo $p$, và gọi $a$ là số dư của $c^{(p-1)/4}$. Khi đó $p$ là ước của $a^2+1$, và một ước chung lớn nhất $x+yi$ của $p$ và $a+i$ cho $p=x^2+y^2$.

Cách đọc các ký hiệu: $a,b\in\mathbb Z$ nghĩa là $a$ và $b$ là các số nguyên. Các chữ Hy Lạp $\alpha$, $\beta$, $\kappa$ và $\rho$ (đọc là an-pha, bê-ta, cáp-pa và rô) là tên của các địa chỉ. Thặng dư bậc hai là số dư của một số chính phương, như ở Chương 3.

Vì sao danh sách ấy đầy đủ? Một số nguyên tố Gauss $\pi=a+bi$ là ước của $\pi\,(a-bi)=N(\pi)$, một số nguyên bình thường, nên $\pi$ là ước của một trong các ước nguyên tố của số ấy. Vậy mọi số nguyên tố Gauss đều nằm trong các số nguyên tố quen thuộc, mà ta đã thấy các số ấy vỡ ra sao. Công thức của $r_2(n)$ có được giống như với $65$. Nếu số nguyên tố $p\equiv1$ có số mũ $e$ trong $n$ thì có $e+1$ cách chọn: lấy $0,1,\dots,e$ mảnh $a+bi$, còn lại là $a-bi$. Với các số nguyên tố dư $3$ và số $2$ thì không có gì để chọn. Vậy $r_2(n)$ bằng $4$ lần tích của mọi số $e+1$, nếu $n$ là xe tốt. Hiệu $d_1(n)-d_3(n)$ cũng bằng tích ấy, vì các ước chứa số nguyên tố dư $3$ triệt tiêu lẫn nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số nguyên Gauss $a+bi$ | Đi theo đường rồi rẽ lên ngõ | Biến một điểm thành một con số |
| $i\cdot i=-1$ | Hai lần quay một góc vuông | Nhân các địa chỉ |
| Chuẩn $a^2+b^2$ | Bình phương quãng đường tới giếng | Nhìn xe gạch như một tích |
| Phép chia có dư | Góc gần nhất của viên gạch nghiêng | Làm cho cách phân tích là duy nhất |
| Hai cách phân tích số $6$ | Chỗ hở trong ô dài | Biết rằng tính duy nhất không tự nhiên mà có |
| $p$ là ước của $(a+i)(a-i)$ | Số mười ba tách ra | Chứng minh định lý Fermat và tìm hai bình phương |

## Thử nghĩ xem

1. Hãy phân tích $3+4i$ thành các số nguyên tố Gauss. Chuẩn của số ấy cho biết phải tìm ở đâu.
2. Hai số $2+i$ và $1+2i$ cùng có chuẩn $5$. Đó có phải là cùng một số nguyên tố ở hai vị trí không?
3. Vì sao đường tròn của $25$ có đúng $12$ điểm mà không phải $16$ như của $65$?

::: {.answers}
**Lời giải.** 1. Chuẩn là $25=5\cdot5$, nên có hai mảnh chuẩn $5$. Thử $(2+i)(2+i)=4+4i-1=3+4i$. Đó là một bình phương. 2. Không. Quay $2+i$ ta được $-1+2i$, $-2-i$ và $1-2i$, không có $1+2i$. Nhưng $1+2i$ là mảnh kia được quay đi: $(2-i)\cdot i=1+2i$. 3. Cả hai mảnh đều lấy từ số nguyên tố $5$, và thứ tự không quan trọng. Vậy có ba cách chọn: hai lần $2+i$, mỗi loại một lần, hoặc hai lần $2-i$. Chúng cho $3+4i$, $5$ và $3-4i$, và mỗi số có bốn lần quay.
:::

## Ghi chú lịch sử

**Một cái tên dở.** Năm 1832, Carl Friedrich Gauss viết về những con số này và phàn nàn về tên gọi của chúng. Ông cho rằng đề tài này bị "một màn tối bí ẩn" bao quanh, phần lớn là do cách ký hiệu không khéo. Giá như người ta gọi $1$, $-1$ và căn bậc hai của $-1$ là đơn vị *thuận*, *nghịch* và *ngang*, thay vì dương, âm và ảo (thậm chí là không thể có), thì đã chẳng có gì tối tăm như thế. Ngang tức là sang bên cạnh. Vậy là ông đã nhìn thấy con ngõ. Nhưng thiên hạ vẫn cứ gọi là "số ảo", và từ đó đến nay các bác đưa thư vẫn khổ vì chuyện ấy.

*Nguồn: MacTutor, "Quotations: Carl Friedrich Gauss".*

**Có đi bộ đến vô tận được không?** Hãy coi bản đồ các số nguyên tố Gauss là những hòn đá trong một cái hồ. Bắt đầu gần giếng và bước từ hòn đá này sang hòn đá khác. Bước chân không được dài hơn một độ dài cố định mà bạn chọn từ đầu. Có thể đi xa bao nhiêu cũng được không? Năm 1962, Basil Gordon đặt câu hỏi ấy. Nếu chỉ đi trên đường thì câu trả lời là không, vì khoảng trống giữa các số nguyên tố thường lớn bao nhiêu cũng có. Còn với cái hồ thì năm 2014, khi S. Prasad viết về chuyện này, vẫn chưa ai biết. Người ta chỉ biết rằng bước ngắn thì không đủ: nếu bước dài nhất là $6$ thì sớm muộn cũng gặp một con hào chắn lối.

*Nguồn: S. Prasad, "Walks on primes in imaginary quadratic fields", arXiv 1412.2310 (2014).*
