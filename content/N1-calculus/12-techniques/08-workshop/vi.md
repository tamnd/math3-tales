---
title: Xếp lại hộp đồ
form: 2
quote: "Chuyện nào tôi cũng có hai mặt, vậy mà lần nào người ta cũng chỉ ghi có một."
by: "Một đồng xu, sau lần tung thứ sáu mươi"
---

Cái hộp đồ không đóng lại được nữa. Bác đào giếng bèn dốc ngược hộp lên bàn bếp của giáo sư Abel, và mọi thứ rơi ra: sin, căn, tấm ván có cạnh lõm còn dính cát, một tờ khai đóng ba con dấu, nửa cái bình. Trước khi về lại ngăn của mình, món nào cũng được đem ra thử thêm một lần. Bạn cần một cây nến, một tờ giấy, một con dao, mười đồng xu và một cây bút chì.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: con sóng từ cây nến

Cuốn tờ giấy thật chặt quanh cây nến, hai ba vòng, rồi dán lại bằng một mẩu băng dính. Bây giờ cắt cả giấy lẫn nến bằng một nhát thẳng, nhưng chếch. (Bác đào giếng cắt bằng con dao to của bác. Bạn hãy nhờ người lớn.) Mở giấy ra thì mép giấy trông thế nào? Hãy vẽ điều bạn đoán ra trước đã.

Mép giấy uốn thành sóng, không có góc nhọn nào. Giấy cuốn quanh nến hai ba vòng, nên mở ra ta thấy hai ba con sóng nối nhau.

Vì sao lại là sóng? Dựng cây nến đứng thẳng, và giả sử nến dày $2{,}2$ cm, tức là bán kính $1{,}1$ cm. Nhát cắt lên cao đều đặn từ trái sang phải. Nếu cắt chếch $45$ độ thì cứ sang phải $1$ cm, nhát cắt lại lên cao $1$ cm. Vậy tại một điểm trên vành nến, độ cao của nhát cắt chỉ phụ thuộc vào việc điểm ấy lệch sang phải bao xa. Bây giờ hãy đi quanh cây nến một góc $\varphi$, bắt đầu từ phía trước mặt. Khi đó bạn lệch sang phải so với giữa nến một đoạn $1{,}1\cdot\sin\varphi$, và nhát cắt ở đó cũng cao thêm đúng ngần ấy. Trên tờ giấy mở ra, góc trở thành độ dài, và bạn nhìn thấy đồ thị của hàm sin. Một con sóng dài bằng chu vi cây nến, $2{,}2\cdot\pi\approx6{,}9$ cm, và cao $2{,}2$ cm.

![Hình 1. Nhát cắt chạy vòng quanh cây nến, và mép giấy mở ra là một con sóng. Xoay nửa vòng quanh dấu chấm, mảnh trên phủ khít mảnh dưới.](figs/01-vi.svg)

Tiếp theo, vẽ một hình chữ nhật bao trọn một con sóng, cao vừa bằng con sóng. Hãy bắt đầu ở chỗ mép giấy đang ở độ cao chính giữa. Cắt một tờ giấy khác đúng cỡ ấy, dài $6{,}9$ cm và cao $2{,}2$ cm, rồi vẽ lại con sóng lên đó. Cắt dọc theo con sóng, bạn được một mảnh trên và một mảnh dưới. Xoay mảnh trên nửa vòng rồi đặt lên mảnh dưới. Hai mảnh y hệt nhau! Vậy phía dưới con sóng là đúng một nửa hình chữ nhật, ở đây chừng $7{,}6$ cm².

Ở chuyện thứ ba, ta đã cần điều này cho $\sin^2t$. Theo công thức $\sin^2t=\frac12-\frac12\cos2t$, đây cũng là một con sóng như thế, chạy giữa $0$ và $1$. Từ $0$ đến $\pi$ có trọn một con sóng. Nó lấp đầy một nửa hình chữ nhật dài $\pi$ và cao $1$:

$$\int_0^\pi\sin^2t\,dt=\frac\pi2\approx1{,}571 .$$

Như vậy trên trọn một con sóng, độ cao trung bình của $\sin^2t$ là một nửa, và hai mảnh giấy cho ta thấy vì sao.

### Thí nghiệm thứ hai: số π từ mười đồng xu

Tung mười đồng xu một lượt và xem có đúng năm mặt ngửa không. Nếu đúng thì gạch một vạch lên giấy. Làm như vậy $60$ lần. (Bốn người cùng làm thì mất chừng mười lăm phút.) Sẽ có bao nhiêu vạch? Hãy ghi lại số bạn đoán.

Thật ra chừng $15$. Mười đồng xu có thể rơi theo $2^{10}=1024$ cách. Bao nhiêu cách có đúng năm mặt ngửa? Hãy chọn lần lượt năm đồng: có $10\cdot9\cdot8\cdot7\cdot6=30\,240$ cách chọn. Nhưng cùng năm đồng ấy có thể được chọn theo $5!=120$ thứ tự, nên chỉ có $\frac{30\,240}{120}=252$ cách. Số này cũng viết là $\frac{10!}{5!\cdot5!}$. Tỉ lệ là $\frac{252}{1024}\approx0{,}246$.

Bây giờ lấy $2n$ đồng xu. Tỉ lệ là $\frac{(2n)!}{n!\cdot n!}$ chia cho $2^{2n}=4^n$. Theo công thức Stirling, ta được

$$(2n)!\approx\sqrt{4\pi n}\cdot4^n\Bigl(\frac ne\Bigr)^{2n},\qquad n!\cdot n!\approx2\pi n\Bigl(\frac ne\Bigr)^{2n} .$$

Trong tỉ lệ, hai lũy thừa lớn triệt tiêu nhau, và $4^n$ cũng mất. Còn lại $\frac{\sqrt{4\pi n}}{2\pi n}$, tức là $\frac1{\sqrt{\pi n}}$:

$$\frac{(2n)!}{n!\cdot n!\cdot4^n}\approx\frac1{\sqrt{\pi n}} .$$

Với $n=5$, số này là $0{,}252$, gần với tỉ lệ thật. Cho nên nếu $s$ là tỉ lệ số vạch của bạn thì $\pi$ vào khoảng $\frac1{5s^2}$.

| Số vạch trong $60$ lần | $13$ | $15$ | $17$ |
|---|---:|---:|---:|
| Tỉ lệ $s$ | 0,217 | 0,250 | 0,283 |
| $\pi$ vào khoảng | 4,26 | 3,20 | 2,49 |

![Hình 2. Số mặt ngửa khi tung mười đồng xu. Các cột xếp theo hình quả chuông, cột giữa có tỉ lệ 0,246.](figs/02-vi.svg)

Ra $4{,}26$ thì cũng đừng buồn. May rủi làm số vạch xê dịch ba bốn đơn vị, mà ở đây thế là nhiều. Với lại, dù kiên nhẫn đến vô tận, mười đồng xu cũng không cho bạn $3{,}14$, mà cho $3{,}30$, vì công thức Stirling chỉ là gần đúng. Một trăm đồng xu thì được $3{,}16$. Số $\pi$ này chính là số $\pi$ của ngọn đồi cát. Nó vào công thức Stirling cùng với quả chuông.

### Thí nghiệm thứ ba: bắt một tổng

Cầu thang của ông thủ quỹ, $1+\frac14+\frac19+\frac1{16}+\cdots$, không có bậc cuối. Bạn đi xuống từng bậc, và lúc nào cũng có thể dừng để cầu trượt làm nốt phần còn lại. Cầu trượt cho bạn hai mốc, và tổng của tất cả các bậc nằm giữa hai mốc ấy. *Hãy ép hai mốc lại gần nhau hơn $\frac1{1000}$.* Đoán trước xem cần bao nhiêu bậc. Và nếu không có cầu trượt thì cần bao nhiêu bậc để phần còn thiếu nhỏ hơn $\frac1{1000}$?

Trên màn hình có nút để đi một bậc và nút để đi mười bậc. Tới đích rồi thì chọn một giá khác. Với $\frac1{k^3}$ sẽ nhanh hơn. Với $\frac1k$ thì xảy ra chuyện khác.

::: {.play #caught-sum}
![Hình 3. Mười bậc đầu tiên. Mỗi vạch đứng đi từ mốc dưới lên mốc trên, dấu chấm là tổng khi không có cầu trượt. Trong khung, các vạch của bậc 6 đến 10 được vẽ cao gấp mười lần.](figs/03-vi.svg)

Trên giấy: sau $n$ bậc, cộng thêm $\frac1{n+1}$ để có mốc dưới và $\frac1n$ để có mốc trên. Tổng của các bậc đã đi gọi là tổng riêng. Sau $1$ bậc, tổng riêng là $1$, hai mốc là $1{,}5$ và $2$. Sau $2$ bậc: $1{,}25$, với $1{,}5833$ và $1{,}75$. Sau $5$ bậc: $1{,}4636$, với $1{,}6303$ và $1{,}6636$. Sau $10$ bậc: $1{,}5498$, với $1{,}6407$ và $1{,}6498$. Hai mốc cách nhau $\frac1n-\frac1{n+1}=\frac1{n(n+1)}$. Với $n$ nào thì lần đầu tiên số này nhỏ hơn $\frac1{1000}$?
:::

Với $\frac1{k^3}$, phần dư nằm giữa $\frac1{2(n+1)^2}$ và $\frac1{2n^2}$. Với $\frac1k$, sau mỗi bậc vẫn có một tổng riêng, nhưng không có mốc nào. Ở đó cầu trượt không có tổng, vì vậy không có gì chặn từ phía trên. Số bậc cần thiết được ghi ở cuối phần lời giải, sau các câu đố.

## Câu đố

Câu 1, 2 và 6 ôn lại các chuyện. Câu 3, 4 và 5 cần nghĩ ra một mẹo nhỏ. Câu 7 và 8 khó.

1. Bạn lấy dụng cụ nào? Gọi tên trước, rồi tính diện tích từ $0$ đến $1$ của $x\,e^{x^2}$, $x^2e^x$, $\frac1{4-x^2}$. Và từ $0$ đến $2$: $\sqrt{4-x^2}$. (Chuyện 1 đến 3.)
2. Một cái giếng tốn $\frac1{x\sqrt x}$ đồng một mét, kể từ $1$. Cả giếng tốn bao nhiêu? Tổng $1+\frac1{2\sqrt2}+\frac1{3\sqrt3}+\cdots$ nằm giữa hai số nào? (Chuyện 4 và 5.)
3. Oliver tính $\int_1^2\frac1x\,dx$ bằng từng phần, với hai thừa số $\frac1x$ và $1$. Cậu được $\int\frac1x\,dx=\frac1x\cdot x+\int\frac1x\,dx$, tức là $0=1$. Sai ở đâu? (Chuyện 1.)
4. Kể từ $1$, $\frac1x$ không có tổng, $\frac1{x+1}$ cũng không. Hiệu $\frac1x-\frac1{x+1}$ có tổng không? (Chuyện 2 và 4.)
5. Tính $\int_{-\infty}^{\infty}e^{2x-x^2}\,dx$. Hãy viết số mũ thành $1-(x-1)^2$. (Chuyện 6.)
6. Số $1000!$ có bao nhiêu chữ số? (Chuyện 7. Muốn đếm chữ số thì cần logarit cơ số $10$.)
7. Tính $\int_0^{\pi/2}\frac{\sqrt{\sin x}}{\sqrt{\sin x}+\sqrt{\cos x}}\,dx$. Không dụng cụ nào mở thẳng được bài này. Hãy đi qua cũng khoảng ấy từ đầu bên kia rồi cộng lại.
8. Tính $\int_0^\infty\frac x{(1+x)^3}\,dx$. Mảnh nào có tử là $1$, mảnh nào có tử là $-1$? (Chuyện 2 và 4.)

::: {.answers}
**Lời giải.**

1. Hàm thứ nhất đã có bạn đi kèm: $\frac12e^{x^2}$, nên được $\frac{e-1}2\approx0{,}859$. Hàm thứ hai tính từng phần hai lần: $(x^2-2x+2)e^x$, nên được $e-2\approx0{,}718$. Hàm thứ ba tách thành mảnh: $\frac14\bigl(\frac1{2-x}+\frac1{2+x}\bigr)$, nên được $\frac14\ln3\approx0{,}275$. Hàm thứ tư dùng $x=2\sin t$, hoặc nhìn hình là ra: một phần tư hình tròn bán kính $2$ có diện tích $\pi$.
2. Dụng cụ là $-\frac2{\sqrt x}$, nên cái giếng tốn $2$ đồng. Tổng nằm trên cầu trượt và hơn cầu trượt nhiều nhất bằng bậc đầu: giữa $2$ và $3$. (Vào khoảng $2{,}612$.)
3. Hai nguyên hàm của cùng một hàm có thể khác nhau một hằng số. Chữ $\int\frac1x\,dx$ ở vế trái và ở vế phải không phải cùng một hàm, hai bên lệch nhau $1$. Có cận thì mọi chuyện đều ổn: $\bigl[\frac1x\cdot x\bigr]_1^2=1-1=0$.
4. Có. Dụng cụ là $\ln x-\ln(x+1)=\ln\frac x{x+1}$. Khi $b$ ra xa, giá trị này tiến tới $\ln1=0$, còn tại $1$ là $\ln\frac12$. Vậy tổng là $\ln2\approx0{,}693$. Hai hàm đều không có tổng, mà hiệu của chúng vẫn có thể có.
5. Đó là $e$ nhân với quả chuông đã dời đi $1$. Dời chỗ không làm đổi diện tích, nên kết quả là $e\sqrt\pi\approx4{,}818$.
6. Theo công thức Stirling, logarit cơ số $10$ của $1000!$ là $1000\cdot\log_{10}\frac{1000}e+\frac12\log_{10}(2000\pi)\approx2567{,}6$. Vậy $1000!$ vào khoảng $10^{2567{,}6}$ và có $2568$ chữ số.
7. Thay $x$ bằng $\frac\pi2-x$. Sin và cosin đổi chỗ cho nhau, diện tích giữ nguyên. Hai hàm cộng lại bằng $1$. Vậy hai lần diện tích là $\frac\pi2$, và diện tích là $\frac\pi4\approx0{,}785$.
8. $\frac x{(1+x)^3}=\frac{(1+x)-1}{(1+x)^3}=\frac1{(1+x)^2}-\frac1{(1+x)^3}$. Từ $0$ trở đi, mảnh thứ nhất tốn $1$, mảnh thứ hai tốn $\frac12$. Kết quả là $\frac12$.

**Bắt một tổng.** Cần $32$ bậc, vì $31\cdot32=992$ còn $32\cdot33=1056$. Lúc ấy hai mốc đứng ở $1{,}6445$ và $1{,}6454$. Không có cầu trượt thì cần $1000$ bậc. Điểm chính giữa hai mốc sau $32$ bậc còn tốt hơn cả hai mốc nhiều: đó là $1{,}64494$, và giá trị đúng $\frac{\pi^2}6=1{,}644934\ldots$ cách điểm ấy chưa tới $\frac1{100\,000}$. Với $\frac1{k^3}$ thì cần $10$ bậc.
:::

## Sổ tay của cả chương

Mọi thứ đã về lại trong hộp. Alice ghi vào mặt trong của nắp hộp xem món nào nằm ở đâu.

| Chuyện | Khi nào thì mở | Dụng cụ | Cẩn thận |
|---|---|---|---|
| Ngăn trên cùng | Luôn mở trước tiên. Tìm bạn đi kèm | Cái bảng, đọc ngược | Thêm thừa số không đổi thì được, thêm biến số thì không |
| Chiếc bình từng được dán | Đa thức chia cho đa thức | Các mảnh, ngón cái che vết dán | Chia trước, và mỗi lũy thừa một mảnh |
| Cái nắp tròn | $\sqrt{1-x^2}$ hoặc $1+x^2$, và lũy thừa của sin, cosin | $x=\sin t$ hoặc $x=\tan t$ | Căn của bình phương là giá trị tuyệt đối |
| Cái giếng không đáy | Một đầu bỏ ngỏ, hoặc một chỗ đứt | Dừng lại, rồi cho đầu ấy đi tiếp | Chỗ đứt nào cũng có giới hạn riêng |
| Cầu thang | Một tổng không có điểm dừng | Cầu trượt bên cạnh | Chỉ khi giá đi xuống |
| Quả chuông | $e^{-x^2}$ trên cả đường thẳng | Ngọn đồi, theo vòng và theo lát | Không dùng cho một đoạn |
| Ô số mười bốn | Lũy thừa nhân $e^{-t}$, và giai thừa | Cỗ máy và cái bướu | $\sim$ nói về thương |

::: {.verse}
**Trước khi đào**

| Ngăn trên cùng, mở trước tiên,
| Biết đâu món ấy nằm yên chờ mình.
| Nếu không, ngắm kỹ cái bình,
| Tìm ra vết dán, mặc tình tách đôi.
| Tròn thì đi một vòng thôi.
| Giếng không có đáy: dừng rồi đi xa.
| Ngăn nào trống, chớ bỏ qua:
| Đắp đồi, cắt lát, xem là bao nhiêu.
:::

## Cánh cửa tiếp theo

Cái hộp đã đóng lại được. Bác đào giếng xốc hộp lên vai, thổi tắt cây nến trên mũ, lần đầu tiên sau bảy câu chuyện, và bảo rằng cả nhà đang đợi cơm trưa.

Bác vừa đi khỏi thì có tiếng gõ cửa. Đó là người đưa tin của sở hỏa xa, tay cầm một cuộn giấy. Một đoàn tàu đã chạy suốt đêm, và cứ mười phút lại có người ghi vận tốc một lần. Tàu đã đi được bao xa? Quãng đường là diện tích dưới đường vận tốc, điều đó thì ai cũng biết. Nhưng ở đây không có đường cong, chỉ có những điểm, còn giữa hai điểm thì chẳng ai ngó tới.

![Hình 4. Giờ đầu tiên trên tờ giấy của sở hỏa xa. Chỉ biết vận tốc ở vài thời điểm, mà cần tính diện tích.](figs/04-vi.svg)

"Tôi cần trước mười hai giờ," người đưa tin nói. "Không cần đúng tuyệt đối. Nhưng tôi phải biết sai số lớn nhất là bao nhiêu."

Trên bàn vẫn còn trang cuối tờ khai của bác đào giếng, với danh sách giá đo được. Đó cũng là câu hỏi này. Oliver nhẩm lại cả bảy ngăn, và thấy dụng cụ nào cũng cần một công thức. Chỉ biết vài điểm thì nói được gì về cả diện tích?
