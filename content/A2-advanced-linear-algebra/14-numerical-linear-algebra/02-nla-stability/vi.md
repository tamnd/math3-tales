---
title: Đáp án đúng cho câu hỏi gần đúng
form: 2
quote: "Tôi trả lời đúng đấy chứ. Tại câu hỏi đứng lệch sang trái một chút."
by: "Cỗ máy tính, giá mà có ai hỏi nó"
---

Từ vách buồng báo hiệu thò ra một cái ống đồng, và các gian xưởng bên dưới gửi câu hỏi lên qua cái ống ấy. Ai ghé miệng nói vào đầu dưới thì ở đầu trên nghe cũng như đang sổ mũi. Vì thế bác Gilmirk ghi ngay từng câu hỏi ra giấy, và câu nào có hai phần thì bác dùng hai mẩu giấy.

Câu hôm nay có hai phần. Tít dưới sâu, trong một gian xưởng, có một cỗ máy với hai mặt số vặn được và hai đồng hồ đo để đọc. Mặt số thứ nhất hầu như không lay nổi đồng hồ thứ nhất: vặn thêm hẳn một đơn vị thì kim chỉ nhích một phần vạn. Ba số còn lại trên tấm biển của máy đều là $1$. Gian xưởng muốn biết phải đặt hai mặt số $x$ và $y$ thế nào để hai đồng hồ chỉ $1$ và $2$. Bác Gilmirk chép lên hai mẩu giấy, mỗi mẩu một dòng:

$$0{,}0001\,x+y=1,\qquad x+y=2.$$

![Hình 1. Cỗ máy dưới xưởng. Mỗi sợi dây mang con số cho biết mặt số lay đồng hồ đo mạnh đến đâu.](figs/01-vi.svg)

Alice giải trên giấy trước, vì cô bé chưa quên cỗ máy tính và một trăm cái hộp. Muốn khử $x$ thì lấy dòng này trừ đi một bội của dòng kia. Cô lấy dòng thứ hai trừ $10\,000$ lần dòng thứ nhất. Còn lại $-9999\,y=-9998$, vậy $y=\frac{9998}{9999}$, rồi $x=\frac{10000}{9999}$. Viết ra số thập phân thì vào khoảng $1{,}0001$ và $0{,}9999$. Nghe hợp lý đấy, cô nghĩ. Hai mặt số đều gần như chỉ $1$.

## Mẩu giấy thứ nhất vào trước

Bác Gilmirk đút hai mẩu giấy vào máy, mẩu thứ nhất nằm trên, rồi quay tay quay. Máy chỉ giữ ba chữ số. Sau mỗi phép tính, nó lấy số gần nhất vừa ô kính, mà ở quanh $10\,000$ thì hai số bên cạnh là $9990$ và $10\,100$.

| Bước | Trên giấy | Trong ô kính |
|---|---:|---:|
| Số nhân | 10 000 | 10 000 |
| $1-10\,000$, số đứng trước $y$ | $-9999$ | $-10\,000$ |
| $2-10\,000$, ở vế phải | $-9998$ | $-10\,000$ |
| $y$ | 0,9999 | 1,00 |
| $x=(1-y)/0{,}0001$ | 1,0001 | 0 |

Máy trả lời: $x$ bằng $0$, $y$ bằng $1$. Với $y$, nó chỉ lệch một tẹo. Nhưng $x$ lại tính từ $1-y$, mà tất cả những gì còn lại trong $1-y$ chính là phần vừa bị làm tròn mất. Gian xưởng đặt hai mặt số ở $0$ và $1$ rồi nhìn lên. Đồng hồ thứ nhất chỉ $1$. Đồng hồ thứ hai cũng chỉ $1$, trong khi nó phải chỉ $2$.

![Hình 2. Những số thật ở gần 10 000 và những vạch mà máy có. Ba câu hỏi khác nhau dồn về cùng một vạch.](figs/02-vi.svg)

Hãy nhìn lại vế phải. Số $2$ trên mẩu giấy thứ hai được cộng vào $-10\,000$ rồi biến mất. Giả sử mẩu giấy ghi $3$ thì ta có $-9997$, và ô kính vẫn hiện $-10\,000$. Cỗ máy đã đọc mẩu giấy thứ hai xong rồi đốt nó đi.

## Oliver đánh rơi câu hỏi

Cái ống hắng giọng, bảo rằng sai rồi. Bác Gilmirk thở dài, rút hai mẩu giấy ra. Oliver sốt sắng cầm giúp bác, rồi hắt hơi một cái. Cả hai mẩu giấy lướt vào gầm bếp. Lúc khều được chúng ra, cậu không còn nhớ mẩu nào nằm trên. Vớ được mẩu nào trước, cậu đút mẩu ấy vào trước. Thế rồi cậu thấy nóng ran hai tai, vì chắc mẩm mình đã làm hỏng hết cả.

Cậu đã để dòng thứ hai nằm trên. Lần này, máy lấy dòng kia trừ đi $0{,}0001$ lần dòng $x+y=2$. Trước $y$ là $1-0{,}0001=0{,}9999$, ô kính hiện $1{,}00$. Ở vế phải là $1-0{,}0002=0{,}9998$, ô kính cũng hiện $1{,}00$. Vậy $y=1$, và $x=2-1=1$.

Gian xưởng đặt hai mặt số ở $1$ và $1$. Đồng hồ thứ hai chỉ $2$. Đồng hồ thứ nhất chỉ $1{,}0001$, mà dưới ấy chẳng ai tinh mắt đến vậy.

Trên giấy, hệ phương trình không bận tâm dòng nào nằm trên. Cỗ máy thì có, vì theo thứ tự này nó phải cộng những số lớn gấp vạn lần những số trong câu hỏi, còn theo thứ tự kia thì khỏi.

## Bát canh của bàn bên

Đáp án $(1;1)$ vẫn chưa phải là đáp án thật. Vậy nó là gì? Alice thay nó vào cả hai dòng. Dòng thứ hai đúng hẳn. Dòng thứ nhất cho $0{,}0001+1=1{,}0001$. Vậy $(1;1)$ là đáp án đúng hoàn toàn của một câu hỏi khác:

$$0{,}0001\,x+y=1{,}0001,\qquad x+y=2.$$

Câu hỏi này khác câu của ta ở đúng một chỗ, và chỉ khác một phần vạn. Có đút nó vào máy thì chỗ ấy ô kính vẫn hiện $1{,}00$ như trước. Đối với cỗ máy, hai câu hỏi chỉ là một.

::: {.verse}
**Bát canh bàn bên**

| Tôi kêu một bát đậu xanh,
| Người ta bưng tới canh hành bốc hơi.
| "Đúng rồi," anh nọ bảo tôi,
| "Đúng là món của khách ngồi bàn bên."
|
| Nhìn sang, hai cái bàn liền,
| Khuỷu tay tôi đã tì lên khăn người.
| Thế là tôi húp, tươi cười:
| Canh ngon, lại đúng của người kề bên.
:::

Còn câu hỏi của $(0;1)$ thì ở cách đây bao xa? Hãy sửa dòng thứ hai thành $s\,x+t\,y=r$ sao cho $x=0$ và $y=1$ vừa khớp. Khi đó $t$ phải bằng $r$. Nhưng hai số ấy vốn là $1$ và $2$, nên ít nhất một số phải xê dịch nửa đơn vị. Đó không còn là bàn bên nữa, đó là một cái bàn ở thành phố khác.

Vậy có hai cách nói một đáp án sai bao nhiêu. **Sai số tiến** là khoảng cách từ đáp án đến đáp án thật. **Sai số lùi** là khoảng cách từ câu hỏi đến câu hỏi gần nhất mà với nó đáp án đúng hoàn toàn.

![Hình 3. Bên trái là các câu hỏi, bên phải là các đáp án. Cách tính đúng dẫn từ trái sang phải. Sai số tiến đo ở bên phải, sai số lùi đo ở bên trái.](figs/03-vi.svg)

| Thứ tự hai mẩu giấy | Đáp án | Sai số tiến, số lớn nhất | Sai số lùi, số lớn nhất |
|---|---|---:|---:|
| Như lúc đầu | $(0;1)$ | 1,0001 | 0,5 |
| Như Oliver xếp | $(1;1)$ | 0,0001 | 0,0001 |

Sai số lùi dễ xét hơn. Câu hỏi thì lúc nào ta cũng biết, còn đáp án thật thì hiếm khi. Mà bản thân câu hỏi cũng có bao giờ thật chính xác đâu. Các con số của nó đến từ đồng hồ đo, từ nét phấn trên bánh xe, hoặc từ một cỗ máy khác. Nếu máy chỉ xê dịch chúng ít hơn mức ấy thì chẳng ai trách nó được điều gì.

Và đây là điều người ta đòi hỏi ở một cách tính. Nó **ổn định lùi** nếu với mỗi câu hỏi, đáp án của nó là đáp án đúng hoàn toàn của một câu hỏi gần như thế: so với độ lớn của câu hỏi, phần xê dịch nhiều nhất là một bội nhỏ $c$ của đơn vị làm tròn $u$. Số $c$ có thể phụ thuộc vào số mặt số, nhưng không phụ thuộc vào những con số trong câu hỏi. Với máy của ta, $u$ bằng nửa phần trăm. Cách tính nào phải xê dịch câu hỏi tới nửa đơn vị thì không thuộc loại này.

Không phải ở đâu cũng đòi được như vậy. Hãy nhân cột $(1;1{,}01)$ với hàng $(1{,}01;1{,}02)$. Bảng đúng và bảng của máy là

$$\begin{pmatrix}1{,}01&1{,}02\\1{,}0201&1{,}0302\end{pmatrix},\qquad\begin{pmatrix}1{,}01&1{,}02\\1{,}02&1{,}03\end{pmatrix}.$$

Mỗi số ở bảng bên phải đều tốt hết mức mà ba chữ số cho phép. Nhưng một cột nhân với một hàng thì hàng dưới bao giờ cũng là bội của hàng trên, và khi ấy hai tích chéo góc phải bằng nhau. Ở bảng bên phải, chúng là $1{,}01\cdot1{,}03=1{,}0403$ và $1{,}02\cdot1{,}02=1{,}0404$. Vậy có sửa cột và hàng thế nào cũng chẳng ra đúng bảng này. Đáp án thì chính xác, mà nó chẳng thuộc về câu hỏi nào.

## Số lớn nhất nằm trên

Giờ Oliver muốn biết vì sao mình lại giỏi thế. Quy tắc đằng sau rất ngắn. Trước mỗi bước, hãy nhìn các số đứng trước ẩn sắp bị khử, rồi đưa dòng có số lớn nhất lên trên, không kể dấu. Số nằm trên ấy là phần tử trụ, và cách làm này gọi là **chọn trụ từng phần**. Khi đó mỗi số nhân là thương của một số với một số ít ra cũng lớn bằng nó, nên độ lớn không quá $1$.

Vậy đã yên tâm chưa? Trong một bước, số $a$ thành $a-m\,b$, và $m$ có độ lớn không quá $1$. Vậy độ lớn lớn nhất nhiều lắm là tăng gấp đôi. Có $n$ dòng thì có $n-1$ bước, nên các số có thể lớn lên nhiều nhất $2^{n-1}$ lần. Có tấm biển làm đúng như thế thật:

$$\begin{pmatrix}1&0&0&1\\-1&1&0&1\\-1&-1&1&1\\-1&-1&-1&1\end{pmatrix}$$

Các số được đem ra so đều có độ lớn $1$, nên chẳng dòng nào đổi chỗ. Mỗi bước, ta cộng dòng trên cùng vào các dòng bên dưới. Cột cuối thành $1,2,2,2$, rồi $1,2,4,4$, rồi $1,2,4,8$.

![Hình 4. Cột cuối của tấm biển trước bước thứ nhất và sau mỗi bước trong ba bước.](figs/04-vi.svg)

Với $60$ dòng, con số ấy là $2^{59}$. Nhân với đơn vị làm tròn $2^{-53}$ của máy tính điện tử thì được $64$, nên lời hứa "chỉ xê dịch câu hỏi một phần nhỏ" coi như không còn. Nhưng trong thực tế, hiếm lắm mới gặp một tấm biển như vậy. Nếu điền các tấm biển bằng những số ngẫu nhiên thì mức tăng vẫn nhỏ.

![Hình 5. Các số lớn lên bao nhiêu lần. Trên trục đứng, mỗi vạch gấp mười vạch dưới nó. Chấm là tấm biển xấu, vòng tròn là trung bình của 25 tấm biển ngẫu nhiên.](figs/05-vi.svg)

Vì sao trong thực tế mức tăng lớn lại hiếm đến thế, đến nay người ta vẫn chưa hiểu hết. Nếu các số không lớn lên nhiều thì phép khử có chọn trụ từng phần là ổn định lùi. Điều này ta tạm tin. Wilkinson đã chứng minh năm 1961, và cuốn sách của Higham nhắc ở phần ghi chú dưới đây trình bày đầy đủ trong Chương 9.

Có một cách không phải lo chuyện số lớn lên. Ở Chương 10 của A1, một tấm biển được tháo thành những phép quay hay phép phản xạ và một tam giác. Phép quay và tấm gương không làm thay đổi độ dài nào, nên một sai số đi qua chúng thì lúc ra vẫn dài đúng như lúc vào. Cách tính dùng gương ổn định lùi với mọi tấm biển. Điều này ta cũng tạm tin, phần chứng minh nằm ở tập C3.

## Khi chính câu hỏi run rẩy

Câu hỏi tiếp theo từ cái ống nói về hai thanh sắt. Không ai đánh rơi gì cả, và chẳng số nào nằm trên một số lớn hơn nó. Hai thanh cho hai dòng $x+y=2$ và $x+1{,}01\,y=2{,}003$. Đáp án thật là $x=1{,}7$ và $y=0{,}3$, nhẩm lại là thấy ngay. Ô kính ghi $2{,}003$ thành $2{,}00$, các số khác thì vừa cả. Lấy dòng thứ hai trừ dòng thứ nhất còn $0{,}01\,y=0$, và máy trả lời $(2;0)$.

Alice đi tìm lỗi. Máy đã trả lời câu hỏi có $2$ thay cho $2{,}003$, và trả lời câu ấy không sai chút nào. Sai số lùi của nó là $0{,}003$, chẳng nhiều hơn chỗ mà các bánh số xưa nay vẫn làm mất. Vậy mà mặt số nào cũng lệch tới $0{,}3$.

![Hình 6. Nếu số đọc có thể lệch tới 0,003 thì đáp án có thể ở bất cứ đâu trong vùng dài và mảnh này. Đáp án thật ở chính giữa, đáp án của máy ở gần một đầu.](figs/06-vi.svg)

Hai đường thẳng gần như là một. Vì thế số đọc chỉ nhích một tẹo là giao điểm của chúng chạy đi rất xa. Đó là lỗi của câu hỏi, và cách tính nào gặp nó cũng khổ. **Số điều kiện** $\kappa$ của tấm biển, đã gặp ở Chương 13, cho biết khổ đến mức nào: lấy hệ số lớn nhất mà tấm biển kéo dài một cú đẩy, chia cho hệ số nhỏ nhất. Với những sai số nhỏ, và chấp nhận hơn kém một chút, ta có

$$\text{sai số tiến}\le\kappa\cdot\text{sai số lùi},$$

trong đó cả hai sai số đều tính bằng phần so với toàn bộ độ dài. Với hai thanh sắt, $\kappa$ vào khoảng $402$. Phần xê dịch $0{,}003$ bằng $0{,}11$ phần trăm độ dài của cặp số đọc, tức là $2{,}83$. Vậy phải chuẩn bị tinh thần cho $402\cdot0{,}11$, chừng $43$ phần trăm. Thực tế là $25$ phần trăm: lệch $0{,}42$ trên độ dài $1{,}73$.

Cứ gấp mười lần là mất một chữ số. Vậy hai thanh sắt ngốn mất $\log_{10}402$, chừng $2{,}6$ chữ số, mà máy chỉ có ba. Máy tính điện tử có gần $16$ chữ số nên vẫn còn mười ba chữ số tốt. Cách tính chịu trách nhiệm về sai số lùi, câu hỏi chịu trách nhiệm về $\kappa$.

Bác Gilmirk thích câu ấy đến nỗi chép luôn lên ô cửa, ngay dưới câu hỏi của Alice. Nhưng cái ống lại hắng giọng. Lần này có một gian xưởng muốn biết các trị riêng của một tấm biển có năm mặt số, tức là những hệ số mà nó kéo dài các mũi tên giữ nguyên phương. Chúng là nghiệm của một phương trình bậc năm, mà phương trình như thế thì nói chung không có công thức nghiệm. Khi không quy tắc nào giải nổi phương trình, người ta biết đút gì vào máy đây?

## Con đường đã đi

![Hình 7. Đường đi của truyện. Hàng trên nói về cách tính, ở hàng dưới câu hỏi góp thêm phần của nó.](figs/07-vi.svg)

Cùng một hệ mà ra hai đáp án, và thứ tự các dòng đã quyết định chuyện ấy. Đáp án tốt không phải đáp án thật, nhưng nó thuộc về một câu hỏi mà máy không phân biệt nổi với câu của ta. Đưa số lớn nhất lên trên thì các số nhân đều nhỏ. Sau đó mà vẫn còn sai thì đấy là việc riêng của câu hỏi.

::: {.verse}
**Trách ai bây giờ?**

| Đáp án sai rồi đấy,
| Khoan đã, trách ai đây?
| Hãy tìm xem câu hỏi
| Nào khớp đáp án này.
|
| Câu ấy ngay sát vách
| Thì cách tính vẫn hay.
| Đáp án còn xa lắc
| Là câu hỏi lung lay.
:::

## Bí mật toán học

> **Hai loại sai số.** Một cách tính phải tính $y=f(x)$ và cho ra $\hat y$. **Sai số tiến** là $\lVert\hat y-y\rVert$. Nếu $\hat y=f(\hat x)$ thì $\lVert\hat x-x\rVert$ là một **sai số lùi**, và người ta lấy số nhỏ nhất.
>
> **Ổn định lùi.** Một cách tính là ổn định lùi nếu với mỗi $x$ có một $\hat x$ sao cho
>
> $$\hat y=f(\hat x),\qquad\lVert\hat x-x\rVert\le c\,u\,\lVert x\rVert,$$
>
> trong đó $c$ phụ thuộc vào kích thước bài toán nhưng không phụ thuộc vào $x$ và $u$.
>
> **Quy tắc chia hai phần.** Khi $\kappa\,c\,u$ còn nhỏ, sai số tiến tương đối nhiều nhất vào cỡ $\kappa$ lần sai số lùi tương đối.
>
> **Chọn trụ từng phần.** Mỗi số nhân có độ lớn không quá $1$, và với $n$ dòng thì các số lớn lên nhiều nhất $2^{n-1}$ lần. Nếu mức tăng nhỏ thì cách tính ổn định lùi. Cách dùng gương để có $A=QR$ thì ổn định lùi với mọi $A$.

Trong ô này, các chữ cái nhận việc mới: $x$ là cả câu hỏi, chẳng hạn cả sáu con số trên hai mẩu giấy, $y$ là cả đáp án, còn $f$ là con đường đúng dẫn từ câu hỏi đến đáp án của nó. Hai cặp vạch đứng đo độ dài, còn "tương đối" nghĩa là đã chia cho độ dài của chính vật ấy. Chiếc mũ đánh dấu những gì thuộc về cỗ máy. Số $\kappa$ thuộc về câu hỏi, số $c$ thuộc về cách tính.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sai số tiến | Chiếc đồng hồ đo chỉ sai | Nói ta còn cách đáp án thật bao xa |
| Sai số lùi | Bát canh của bàn bên | Đánh giá một cách tính khi chưa biết đáp án thật |
| Chọn trụ từng phần | Hai mẩu giấy đổi chỗ | Giữ cho các số nhân không quá $1$ |
| Mức tăng $2^{n-1}$ | Cột 1, 2, 4, 8 | Biết khi nào lời hứa hết giá trị |
| $\kappa$ nhân sai số lùi | Hai thanh sắt gần như là một | Chia lỗi cho công bằng giữa câu hỏi và cách tính |

Ai tính một cây cầu hay đường bay của một vệ tinh cũng phải biết cả hai điều: cách tính có ổn định không, và câu hỏi run rẩy đến mức nào.

## Thử nghĩ xem

1. Hai mẩu giấy ghi $0{,}0001\,x+y=1$ và $x+y=4$. Máy trả lời gì khi mẩu thứ nhất nằm trên, và trả lời gì khi mẩu thứ hai nằm trên? Đáp án sau đúng hoàn toàn với câu hỏi nào?
2. Một chương trình giải hệ trên máy tính điện tử là ổn định lùi, với sai số lùi tương đối vào cỡ $10^{-15}$. Tấm biển có $\kappa=10^8$. Có thể trông đợi bao nhiêu chữ số đúng?
3. Một người bạn nói: "Đáp án của tớ khớp với cả hai đồng hồ đo đến ba chữ số, vậy hai mặt số cũng đúng đến ba chữ số." Bạn sẽ trả lời thế nào?

::: {.answers}
**Lời giải.** 1. Khi mẩu thứ nhất nằm trên, số nhân là $10\,000$, và ở vế phải $4-10\,000=-9996$ thành $-10\,000$. Vậy lại có $y=1$ và $x=0$. Khi mẩu thứ hai nằm trên, máy được $1-0{,}0004=0{,}9996$, hiện $1{,}00$, nên $y=1$ và $x=4-1=3$. Đáp án này đúng hoàn toàn nếu mẩu thứ nhất ghi $1{,}0003$ thay cho $1$. 2. Sai số tiến vào cỡ $10^8\cdot10^{-15}=10^{-7}$, tức là chừng bảy chữ số. Câu hỏi đã ngốn mất tám chữ số kia. 3. Đồng hồ đo khớp cho biết sai số lùi nhỏ. Các mặt số chỉ đúng khi $\kappa$ không lớn. Với hai thanh sắt, $(2;0)$ khớp cả hai đồng hồ đến ba chữ số, vậy mà mỗi mặt số lệch $0{,}3$.
:::

## Ghi chú lịch sử

**Tính bằng tay.** Trong chiến tranh, Jim Wilkinson tính xem các vụ nổ và đạn pháo diễn biến ra sao. Lúc đầu ông thử tìm công thức, nhưng chẳng bao lâu thì nhận ra phải tính bằng số gần đúng. Ông làm việc trên một chiếc máy tính cơ khí và tự quay tay quay của nó. Về sau, khi đã có máy tính thật, ông phát triển phép phân tích sai số lùi trong truyện này. Cuốn *Rounding Errors in Algebraic Processes* của ông ra đời năm 1963.

*Nguồn: J. J. O'Connor và E. F. Robertson, James Hardy Wilkinson, MacTutor History of Mathematics, University of St Andrews.*

**Khởi đầu là đa thức.** Nicholas Higham viết rằng Wilkinson đã phát triển và phổ biến phép phân tích sai số lùi trong những năm 1950 và 1960. Thoạt tiên ông dùng nó cho nghiệm của đa thức. Những thành công lớn nhất của nó thì đến trong đại số tuyến tính.

*Nguồn: N. J. Higham, What Is Backward Error?, nhigham.com, 25/3/2020.*

**Một câu hỏi còn bỏ ngỏ.** Mức tăng lớn khi chọn trụ từng phần không chỉ có trong sách giáo khoa. Chẳng hạn, Wright đã gặp nó ở những tấm biển đến từ một bài toán thực tế. Tuy vậy, phần lớn các trường hợp mức tăng chỉ vừa phải, và giải thích điều đó, theo lời Higham, là "một trong những bài toán nổi bật còn bỏ ngỏ của giải tích số". Ông viết như thế trong một bài ngắn, trong danh mục tài liệu có bài báo năm 1961 của Wilkinson. Phần trình bày dài nằm trong cuốn *Accuracy and Stability of Numerical Algorithms* (bản thứ hai, 2002).

*Nguồn: N. J. Higham, What Is the Growth Factor for Gaussian Elimination?, nhigham.com, 14/7/2020.*
