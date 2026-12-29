---
title: Cuốn sổ của một nghìn bông hoa
form: 2
---

Muốn sang vườn của bà Margaret, phải đi qua một cây cầu gỗ hẹp đến nỗi hai người lịch sự gặp nhau trên cầu thì không ai qua được, vì người nào cũng đứng lại nhường người kia. Bên kia cầu, những lối đi nhỏ cứ quanh co giữa các luống hoa, như thể chúng đã quên mất mình định đi đâu. Mùa xuân, hoa diên vĩ nở kín cả vườn. Ai chịu đứng yên thật lâu sẽ nghe thấy tiếng chúng mở cánh, khẽ như tiếng lật một trang sách.

Diên vĩ là loài hoa vội vàng. Chúng nở vào buổi sáng, và chỉ vài hôm sau đã tàn. Bởi vậy sáng nào cũng thế, trước khi tưới cây, bà Margaret mang một chiếc thước nhỏ và một cuốn sổ ra vườn, cúi xuống từng bông hoa mới nở rồi ghi lại kích thước của nó, cẩn thận như thợ may đo áo cho một vị khách quý. Hoa thì tàn, còn những con số thì không biết tàn. Đến mùa xuân này, trong sổ đã có một nghìn bông.

Oliver mở sổ ra, định bụng sẽ gặp một khu vườn. Cậu chỉ gặp những con số. Chúng đứng thành hàng ngay ngắn từ trang này sang trang khác, như một đội lính đã đứng nghiêm lâu đến mức chẳng còn ai nhớ là để làm gì.

"Cháu tưởng đây là sổ về hoa," cậu nói, giọng hơi thất vọng.

"Đúng là sổ về hoa đấy," bà Margaret đáp. "Chỉ có điều hoa trong này nói bằng tiếng của những con số. Bà già rồi, nghe không kịp nữa. Bà muốn biết những bông nào giống nhau, và chúng có họp thành từng nhóm hay không."

Hỏi những bông hoa thì đã muộn. Phần lớn hoa trong sổ đã rụng cánh từ những mùa xuân trước. Muốn trả lời bà Margaret, chỉ còn cách học thứ tiếng của những con số.

## Bốn số đo của một bông hoa

Mỗi bông diên vĩ có ba đài hoa to, xòe ra như ba vạt áo choàng, và ba cánh hoa nhỏ hơn mọc xen ở giữa. Bà Margaret đo chiều dài và chiều rộng của một đài hoa, rồi đo chiều dài và chiều rộng của một cánh hoa. Thế là mỗi bông hoa để lại cho đời bốn con số.

![Hình 1. Bốn số đo của một bông diên vĩ. Đây là bông số 3 trong bảng dưới đây.](figs/01-vi.svg)

Alice chép ra năm bông. Mọi số đo đều tính bằng xen-ti-mét.

| Bông hoa | Dài đài hoa | Rộng đài hoa | Dài cánh hoa | Rộng cánh hoa |
|---|---:|---:|---:|---:|
| 1 | 5,1 | 3,5 | 1,4 | 0,2 |
| 2 | 4,9 | 3,0 | 1,4 | 0,2 |
| 3 | 6,3 | 3,3 | 4,7 | 1,6 |
| 4 | 6,5 | 3,0 | 5,8 | 2,2 |
| 5 | 5,9 | 3,0 | 5,1 | 1,8 |

Rồi cô gọt bút chì và gọi từng bông hoa trở lại. Số bảo dài bao nhiêu, cô vẽ dài bấy nhiêu. Năm bông hoa đã tàn từ lâu lần lượt hiện ra trên giấy, đúng với kích thước ngày chúng nở.

![Hình 2. Một đài hoa và một cánh hoa của mỗi bông, vẽ lại từ các số đo theo cùng một tỉ lệ.](figs/02-vi.svg)

Cánh của bông 1 và bông 2 vừa ngắn vừa hẹp, mảnh như vết bút lỡ tay. Cánh của ba bông kia thì dài và rộng, đường hoàng hơn hẳn. Mới có năm bông mà mắt đã thấy hai nhóm. Nhưng cuốn sổ có một nghìn bông, và có lẽ bút chì sẽ hết trước khi hoa hết. Phải tìm cách để những con số tự làm lấy việc này.

## Khu vườn biến thành một ma trận

Bốn số đo của một bông hoa, viết theo đúng thứ tự, tạo thành một vector. Bông thứ nhất là:

$$\mathbf x_1=(5{,}1;\ 3{,}5;\ 1{,}4;\ 0{,}2)$$

Alice xếp năm vector chồng lên nhau, mỗi bông một hàng. Khu vườn, với cả ong bướm và mùi đất ẩm, thu lại thành một bảng số nhỏ nằm gọn trong lòng bàn tay. Bảng ấy gọi là **ma trận dữ liệu**, ký hiệu là $X$.

![Hình 3. Ma trận dữ liệu của năm bông hoa. Đọc theo hàng thì gặp một bông hoa, đọc theo cột thì gặp một đặc điểm.](figs/03-vi.svg)

Đây là một trang sách kỳ quặc, vì đọc ngang hay đọc dọc đều ra chuyện. Đọc ngang hàng 3, ta nghe trọn tiểu sử của bông số 3. Đọc dọc cột 3, ta nghe chuyện về chiều dài cánh hoa, do cả năm bông lần lượt kể.

Tên loài thì phải đứng ngoài. Nó là một cái nhãn, không phải một số đo, và chẳng ai biết cộng "setosa" với "virginica" thì được gì. Bà Margaret để nó ở bên lề, như người ta giữ tấm thiệp đề tên khách, để sau này kiểm tra xem các con số có tự xếp hoa vào đúng nhóm hay không.

Nếu có $n$ vật và mỗi vật có $d$ đặc điểm, ma trận dữ liệu có $n$ hàng và $d$ cột. Cả cuốn sổ là một ma trận $1000\times4$. Không chỉ hoa mới chịu xếp hàng như vậy:

| Mỗi hàng là | Các cột có thể là |
|---|---|
| Một bông hoa | Chiều dài, chiều rộng của đài và cánh |
| Một hành tinh | Khối lượng, bán kính, nhiệt độ |
| Một bức ảnh | Độ sáng của từng điểm ảnh |
| Một thành phố | Dân số, diện tích, lượng mưa |
| Một bản nhạc | Độ mạnh của từng tần số |

Khi đã đứng vào hàng, hành tinh và bông hoa được đối xử như nhau. Điều gì ta sắp làm với hoa, ta cũng làm được với hành tinh.

## Giống nhau nghĩa là gần nhau

Alice chọn hai đặc điểm, kẻ hai trục, rồi chấm mỗi bông hoa thành một điểm. Những điểm ấy rơi xuống trang giấy như những con chim đậu xuống cánh đồng: con nào quen nhau thì đậu gần nhau.

![Hình 4. Mỗi bông hoa là một điểm. Hình này chỉ dùng hai trong bốn số đo.](figs/04-vi.svg)

Hai bông hoa có số đo gần bằng nhau thì hai điểm nằm gần nhau. Hai nhóm hiện ra ngay, mỗi nhóm một góc trời.

Nhưng mỗi bông hoa có tới bốn số đo, nên chỗ ở thật sự của nó là một không gian bốn chiều. Không ai vẽ được không gian ấy, kể cả giáo sư Abel, dù ông từng làm hỏng khá nhiều giấy để thử. May thay, ta không cần nhìn thấy một nơi mới đo được đường đi trong đó. Quy tắc vẫn như trên mặt giấy: lấy hiệu của từng số đo, bình phương, cộng lại, rồi lấy căn bậc hai. Từ bông 1 đến bông 2:

$$\sqrt{0{,}2^2+0{,}5^2+0^2+0^2}\approx0{,}54$$

Làm như vậy với mọi cặp, ta được một bảng đường đi giữa năm bông hoa.

![Hình 5. Khoảng cách giữa các bông hoa, tính bằng cả bốn số đo. Ô càng nhạt thì hai bông càng giống nhau.](figs/05-vi.svg)

Những ô nhạt rủ nhau tụ lại thành hai khối: bông 1 với bông 2, và bông 3, 4, 5 với nhau. Đó chính là hai nhóm trong Hình 2. Lần này không ai phải nhìn hoa cả. Câu hỏi của bà Margaret, bà hỏi bằng tiếng của hoa, đã được dịch sang tiếng của những con số: điểm nào nằm gần điểm nào?

## Bông hoa trung bình không tồn tại

Mỗi bông hoa một điểm, nên một nghìn bông là cả một đám mây. Muốn nói đám mây ở đâu, không cần chỉ từng giọt nước, chỉ cần chỉ vào giữa. Alice thử với năm bông của mình. Cô lấy trung bình từng cột và được một bông hoa mới, một bông chưa ai trồng bao giờ:

$$\mathbf m=(5{,}74;\ 3{,}16;\ 3{,}68;\ 1{,}20)$$

Oliver lập luận rất chặt chẽ. Trung bình nghĩa là bình thường. Bình thường nghĩa là ở đâu cũng có. Vậy thì bông hoa trung bình ở đâu cũng có, và người nào có thước sẽ tìm ra nó trước bữa trà. Cậu cầm thước chạy đi.

Cậu quay về khi trà đã nguội, đầu gối lấm đất. Bông nào vừa đài thì lệch cánh. Bông nào vừa cánh thì lệch đài. Thứ duy nhất trong vườn dài đúng $3{,}7$ xen-ti-mét mà chịu nằm yên cho cậu đo là một con ốc sên, nhưng nó không có đài hoa. Suốt bữa trà, Alice viết bài thơ này lên mép khăn giấy:

::: {.verse}
**Nàng Trung Bình**

| Có một nàng hoa lạ
| Tên gọi là Trung Bình.
| Ai cũng từng nghe nói,
| Chưa ai gặp bóng hình.
|
| Cậu tìm quanh bờ giậu,
| Cậu hỏi suốt vườn sau.
| Cánh vừa thì đài lệch,
| Có bông nào khớp đâu!
|
| Chỉ có bà ốc nhỏ
| Dài đúng cỡ, nằm im.
| Nhưng ốc không có cánh,
| Cậu lại đứng dậy tìm.
|
| "Nàng ở đâu, hỡi gió?"
| Gió cười, khẽ đung đưa:
| "Nàng là nơi cân lại
| Kẻ thiếu với người thừa."
:::

Ngọn gió trong bài thơ nói đúng. Hãy tưởng tượng chiều dài cánh hoa được khắc dọc một tấm ván, và mỗi bông hoa là một quả bóng đặt đúng vào vạch của mình. Năm quả bóng nặng như nhau.

![Hình 6. Trung bình là điểm tựa giữ cho tấm ván thăng bằng. Trong năm bông hoa, không bông nào đứng ở đó.](figs/06-vi.svg)

Đó là chỗ duy nhất có thể đặt điểm tựa mà tấm ván không nghiêng. Tổng các phần kém ở bên trái bằng đúng tổng các phần hơn ở bên phải. Điểm tựa rơi vào khoảng trống giữa hai nhóm, nơi không có quả bóng nào.

Trọng tâm của một chiếc nhẫn cũng vậy. Nó nằm giữa lỗ tròn, nơi không có lấy một chút vàng. Trung bình chỉ cho ta tâm của đám mây. Nó không hứa rằng có ai đang ở nhà.

## Di chuyển khu vườn về gốc tọa độ

Đài hoa của bông số 3 dài $6{,}3$ xen-ti-mét. Như vậy là dài hay ngắn? Con số đứng một mình thì không biết trả lời, cũng như một người sống một mình trên đảo không biết mình cao hay thấp. Phải có ai đó để so. Nàng Trung Bình, tuy không có thật, lại rất hợp với việc này.

Alice lấy từng bông hoa trừ đi trung bình:

$$\mathbf z_i=\mathbf x_i-\mathbf m$$

Việc này gọi là **định tâm** dữ liệu. Các hàng mới tạo thành ma trận $Z$.

![Hình 7. Ma trận đã định tâm. Màu cho biết mỗi số đo lớn hơn hay nhỏ hơn trung bình, và chênh lệch nhiều hay ít.](figs/07-vi.svg)

Bây giờ con số nào cũng biết nói. Đài hoa của bông số 3 thưa rằng nó dài hơn trung bình $0{,}56$ xen-ti-mét. Ở cột chiều dài cánh hoa, hai bông đầu xanh đậm như chiều muộn, ba bông sau ửng màu cam, và hai nhóm lại hiện ra. Mỗi cột có tổng bằng $0$, vì tấm ván vẫn thăng bằng.

Nhưng Oliver thấy lo. Mọi con số đều đã đổi, không còn số nào như cũ. Liệu những bông hoa vốn giống nhau có trở thành xa lạ?

Giáo sư Abel đang đọc báo dưới gốc sồi. Ông không giải thích gì, chỉ đẩy tờ báo từ chỗ nắng sang chỗ râm. Cả trang báo đã sang chỗ khác, vậy mà chữ nào ở cạnh chữ nào vẫn ở nguyên cạnh chữ ấy.

![Hình 8. Định tâm đẩy cả đám mây về gốc tọa độ. Hình dạng của đám mây không đổi.](figs/08-vi.svg)

Đám mây cũng thế. Mọi điểm cùng dời đi một đoạn như nhau, nên khoảng cách giữa chúng vẫn giữ nguyên. Khi so sánh hai bông hoa, phần $\mathbf m$ đã trừ ở cả hai lặng lẽ triệt tiêu:

$$(\mathbf x_i-\mathbf m)-(\mathbf x_j-\mathbf m)=\mathbf x_i-\mathbf x_j$$

"Ta không cần biết khu vườn nằm ở đâu," giáo sư nói, mắt vẫn không rời tờ báo. "Ta cần biết những bông hoa khác nhau như thế nào." Định tâm bỏ đi điều thứ nhất và giữ nguyên vẹn điều thứ hai.

## Đặc điểm nào thay đổi nhiều nhất?

Nhìn lại Hình 7, cột chiều dài cánh hoa rực rỡ nhất, còn cột chiều rộng đài hoa nhợt nhạt như sương. Làm sao nói điều đó bằng một con số? Cộng cả cột thì vô ích, vì tổng lúc nào cũng bằng $0$: bên hơn và bên kém xóa sạch công của nhau. Muốn chúng thôi xóa nhau, ta bình phương từng độ lệch trước khi cộng. Bình phương rồi thì không còn số nào âm nữa.

| Bông hoa | Dài cánh hoa | Lệch so với trung bình | Bình phương |
|---|---:|---:|---:|
| 1 | 1,4 | −2,28 | 5,20 |
| 2 | 1,4 | −2,28 | 5,20 |
| 3 | 4,7 | +1,02 | 1,04 |
| 4 | 5,8 | +2,12 | 4,49 |
| 5 | 5,1 | +1,42 | 2,02 |
| **Tổng** | | **0** | **17,95** |

Chia tổng ấy cho $5-1=4$, ta được khoảng $4{,}49$. Đó là **phương sai** của chiều dài cánh hoa. Căn bậc hai của nó, khoảng $2{,}12$ xen-ti-mét, là **độ lệch chuẩn**. Nó cho biết một bông hoa thường đi lạc khỏi trung bình chừng bao xa.

Chiều rộng đài hoa có phương sai bé nhất, chỉ $0{,}053$. Oliver thấy thương nó, bèn ghi lại riêng cột ấy bằng mi-li-mét. Chỉ một nét bút, mọi số trong cột lớn gấp $10$ lần, và phương sai lớn gấp $100$ lần. Đặc điểm khiêm tốn nhất khu vườn phồng lên như con ếch muốn to bằng con bò.

![Hình 9. Phương sai của bốn đặc điểm. Đổi đơn vị của một cột làm thay đổi thứ tự, dù các bông hoa vẫn như cũ.](figs/09-vi.svg)

Kẻ ít thay đổi nhất bỗng thành kẻ thay đổi nhiều nhất. Vậy mà ngoài vườn, không một bông hoa nào hay biết. Chúng vẫn y nguyên. Chỉ có chiếc thước đã đổi.

Vì vậy, trước khi so sánh các cột, phải xem chúng có cùng đơn vị hay không. Nếu một cột tính bằng xen-ti-mét còn cột kia tính bằng gam, ta chia mỗi cột cho độ lệch chuẩn của chính nó. Việc này gọi là **chuẩn hóa**. Sau đó mọi cột đều có phương sai bằng $1$, như ở phần cuối của Hình 9, và con ếch nào cũng trở lại làm ếch.

## Con đường đã đi

![Hình 10. Từ cuốn sổ đến câu trả lời. Bước chuẩn hóa cần thiết khi các cột có đơn vị khác nhau.](figs/10-vi.svg)

Chiều xuống, bà Margaret gấp sổ lại. Bà bảo rằng nếu áp tai vào bìa và biết cách nghe, ta sẽ nghe thấy những con số hát khe khẽ:

::: {.verse}
**Bài hát của cuốn sổ**

| Mỗi hàng giữ một bông hoa,
| Cột nào cũng kể nét ta muốn tìm.
| Giống nhau, hai điểm nằm im
| Bên nhau một góc, như chim một bầy.
| Trung bình là chỗ ván này
| Thôi không nghiêng nữa, dù đầy hay vơi.
| Dời vườn về gốc thảnh thơi,
| Gần xa vẫn giữ như thời chưa đi.
| Thước dài, thước ngắn, lo gì,
| Chia cho độ lệch, tức thì bằng nhau.
:::

Alice nghe, nhưng mắt cô còn để ở Hình 4. Những bông có cánh dài thì đài cũng dài, như thể hai đặc điểm ấy đã hẹn nhau từ trước. Hoa có biết hẹn nhau không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho $n$ quan sát, mỗi quan sát có $d$ đặc điểm (còn gọi là đặc trưng). **Ma trận dữ liệu** $X\in\mathbb R^{n\times d}$ có hàng thứ $i$ là $\mathbf x_i$.
>
> **Trung bình:** $\mathbf m=\dfrac1n\displaystyle\sum_{i=1}^n\mathbf x_i$.
>
> **Dữ liệu định tâm:** $Z=X-\mathbf 1\mathbf m^{\mathsf T}$, trong đó $\mathbf 1$ là cột gồm $n$ số $1$. Mỗi cột của $Z$ có tổng bằng $0$.
>
> **Phương sai và độ lệch chuẩn của cột $j$:** $s_j^2=\dfrac1{n-1}\displaystyle\sum_{i=1}^n z_{ij}^2$ và $s_j=\sqrt{s_j^2}$.
>
> **Chuẩn hóa:** thay $z_{ij}$ bằng $z_{ij}/s_j$, khi $s_j\ne0$.

Ta chia cho $n-1$ thay vì $n$ vì trung bình được tính từ chính những bông hoa này. Chúng thường nằm quanh trung bình của mình gần hơn một chút so với trung bình thật của cả loài, và số chia nhỏ hơn bù lại phần thiếu ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận dữ liệu | Hàng là bông hoa, cột là đặc điểm | Ghi lại nhiều vật cùng một cách |
| Khoảng cách | Hai khối ô nhạt | Tìm những vật giống nhau |
| Trung bình | Điểm tựa của tấm ván | Biết đám mây nằm ở đâu |
| Định tâm | Đẩy đám mây về gốc | Chỉ giữ lại sự khác biệt |
| Phương sai | Cột màu đậm hay nhạt | Biết đặc điểm nào thay đổi nhiều |
| Chuẩn hóa | Oliver đổi sang mi-li-mét | Không phụ thuộc vào đơn vị |

## Thử nghĩ xem

1. Bà Margaret phát hiện chiếc thước bị mòn, nên mọi chiều dài cánh hoa đều bị ghi dư $0{,}1$ xen-ti-mét. Hình 7 có thay đổi không?
2. Trong Hình 6, nếu bỏ bông số 4 đi thì điểm tựa phải dời sang bên nào?
3. Một cột có phương sai bằng $0$. Điều đó cho biết gì về những bông hoa? Ta có thể chuẩn hóa cột ấy không?

::: {.answers}
**Lời giải.** 1. Không. Mọi số trong cột dư $0{,}1$ thì trung bình cũng dư $0{,}1$, và hai phần dư triệt tiêu khi ta trừ. 2. Sang trái. Bên phải mất đi một quả bóng, nên điểm tựa phải tiến về phía hai bông cánh ngắn. Trung bình mới là $3{,}15$. 3. Mọi bông hoa có cùng một giá trị ở đặc điểm ấy. Ta không thể chuẩn hóa, vì không chia được cho $0$. Cột ấy cũng không giúp phân biệt các bông hoa, nên có thể bỏ đi.
:::

## Ghi chú lịch sử

**Người phi công trung bình.** Năm 1950, Không quân Mỹ có số đo của 4.063 người. Nhiều người nghĩ rằng chỉ cần làm đồ dùng vừa với người trung bình. Gilbert Daniels thử đi tìm người ấy. Ở mỗi số đo, ông coi khoảng 30 phần trăm ở giữa là trung bình, rồi giữ lại những người vẫn còn trung bình sau từng bước.

| Trung bình ở | Số người còn lại |
|---|---:|
| Chiều cao | 1.055 |
| và vòng ngực | 302 |
| và tay | 143 |
| và chân | 73 |
| và lần lượt năm số đo nữa | 28, 12, 6, 3, 2 |
| và số đo thứ mười | 0 |

Giống như Oliver trong khu vườn, Daniels phát hiện ra rằng trung bình có thể là một nơi không có ai cả.

*Nguồn: G. S. Daniels, "The 'Average Man'?", báo cáo kỹ thuật, Wright Air Development Center, tháng 12 năm 1952.*

**Những bông hoa này có thật.** Năm dòng trong sổ của bà Margaret lấy từ một bảng nổi tiếng gồm 150 bông diên vĩ thuộc ba loài: setosa, versicolor và virginica. Nhà thực vật học Edgar Anderson thu thập số liệu, và R. A. Fisher in bảng ấy vào năm 1936. Từ đó, rất nhiều người học thống kê và học máy đã bắt đầu với chính những bông hoa này. Ta sẽ gặp cả khu vườn ở truyện 14.6.

*Nguồn: tài liệu của phần mềm R, "Edgar Anderson's Iris Data"; UCI Machine Learning Repository, "Iris".*
