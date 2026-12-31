---
title: Chỉ có người nguyên
form: 2
quote: Hai trưa thì tôi đi một trưa, ở nhà một trưa. Chưa ai thấy tôi làm cả hai việc ấy trong cùng một ngày.
by: Bà thợ giặt, nói vọng qua mấy bao quần áo
---

Oliver đã cắt đôi một chiếc đệm, và phải đợi cậu quét xong đám lông vũ mới hỏi được vì sao.

Lí do treo ngay trên vách chòi. Hàm phân phối dùng cho hàng khách cũng được, không riêng gì cho tàu, nên Alice đã vẽ một đường cong cho chuyến đò trưa: phía trên mỗi số $x$ là xác suất để có không quá $x$ hành khách. Oliver đặt ngón tay vào chỗ $\tfrac12$ rồi lần thẳng lên. Ở đó đường cong cao $\tfrac18$. Vậy nửa hành khách sẽ đến với xác suất $\tfrac18$, cậu bảo, tức là khoảng tám ngày một lần, thế mà xưa nay chẳng ai nghĩ đến vị ấy.

## Cầu thang trên vách

Người lái đò biết buổi trưa ai có thể đến: bà thợ giặt, ông chỉnh đàn và bà dắt hai con ngỗng. Trung bình hai ngày thì mỗi người đi một ngày, và ông giả thiết là họ độc lập. Như vậy có tám câu chuyện nặng bằng nhau, và ông đếm số hành khách trong từng câu chuyện:

| Số hành khách | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Số câu chuyện trên tám | 1 | 3 | 3 | 1 |

Giờ hãy đi dọc theo đường cong. Tại $x=0$ ta hỏi về không quá 0 hành khách, được một câu chuyện trên tám. Tại $x=\tfrac12$ ta hỏi về không quá nửa hành khách. Đó là những câu chuyện nào? Vẫn chỉ có câu chuyện không ai đến. Tại 0,9 cũng thế. Đến số 1 thì ba câu chuyện cùng nhập vào một lúc, và đường cong nhảy từ $\tfrac18$ lên $\tfrac48$. Rồi lại nằm ngang, vì không câu chuyện nào có 1,4 hành khách. Đường cong nhảy tiếp ở 2, ở 3, và tới đó thì đã lên đến 1.

![Hình 1. Hàm phân phối của chuyến đò trưa là một cầu thang, chỉ lên bậc ở 0, 1, 2 và 3. Tại một phần hai, cầu thang nằm ngang.](figs/01-vi.svg)

Vậy là Oliver tìm được một phần tám thật, có điều đó là phần của những buổi trưa không ai đến. *Độ cao* phía trên một số là xác suất của "không quá số ấy". Còn xác suất của riêng số ấy là *bước nhảy* tại đó, giống như với con tàu ở truyện 3.3. Tại $\tfrac12$ không có bước nhảy nào, nên nửa hành khách có xác suất 0.

Cậu bé cọ ván cầu hỏi xin một nửa chiếc đệm. Từ đó, lúc cọ ván, cậu có chỗ êm để quỳ.

::: {.verse}
**Nửa vị khách**

| Đệm này cậu cắt làm hai,
| Phòng khi nửa vị khách nài sang sông.
| Bậc thang cao thấp ngồi trông,
| Thì ra phần tám là không khách nào.
|
| Chỗ thang có bậc nhô cao
| Là nơi có khách bước vào đò ta.
| Còn nơi thang phẳng lướt qua,
| Đợi thêm nửa vị cũng là uổng công.
:::

## Cho các bước nhảy rơi xuống

Nếu chỉ có bước nhảy là đáng kể thì bỏ phần còn lại đi cũng được. Alice cắt bốn bước nhảy ra khỏi cầu thang, để mỗi bước rơi thẳng xuống sàn. Trên sàn giờ có bốn chiếc **cột**, cao $\tfrac18$, $\tfrac38$, $\tfrac38$ và $\tfrac18$.

![Hình 2. Mỗi bước nhảy của cầu thang rơi xuống thành một cột. Cột ở số 2 dài đúng bằng bước nhảy ở số 2.](figs/02-vi.svg)

Các cột cũng làm thành một hàm số, gọi là **hàm khối xác suất**. Với mỗi số $x$, hàm này cho xác suất $p(x)=\mathbb P(X=x)$. Tại $\tfrac12$ hàm bằng 0, còn tại 2 thì bằng $\tfrac38$.

Làm vậy không mất mát gì. Cộng tất cả các cột tính đến số 2 thì được độ cao của cầu thang tại 2: $\tfrac18+\tfrac38+\tfrac38=\tfrac78$. Mọi câu hỏi khác cũng là một phép cộng cột. Số hành khách là số lẻ? Lấy cột ở 1 và cột ở 3, được $\tfrac38+\tfrac18=\tfrac12$. Tất cả các cột gộp lại bằng 1, vì trưa nào cũng có một số hành khách nào đó.

Một biến ngẫu nhiên được gọi là **rời rạc** nếu lúc nào cũng làm được như thế: có một danh sách các số, số thứ nhất, số thứ hai, số thứ ba, cứ thế tiếp tục, và các cột tại những số ấy cộng lại bằng 1. Danh sách có thể ngắn như ở đây. Lát nữa ta sẽ thấy danh sách cũng có thể dài vô tận.

## Tám tấm vé Chủ nhật

Chuyến đò Chủ nhật thì khác. Có tám người mua vé Chủ nhật, trung bình hai Chủ nhật mỗi người đi một lần, và ta lại giả thiết là họ độc lập. Người lái đò chỉ có bốn chiếc đệm coi được cho ngày Chủ nhật. Bao lâu ông lại phải đi mượn thêm một lần?

Có $2^8=256$ câu chuyện, mỗi câu chuyện có xác suất $\tfrac1{256}$, và chẳng ai muốn chép hết ra thẻ. Nhưng ta chỉ cần biết các cột dài bao nhiêu: có mấy câu chuyện mà trên đò có đúng $k$ người?

Với một người thì có 8. Với hai người, chọn người thứ nhất có 8 cách, người thứ hai còn 7 cách, được 56. Nhưng cặp gồm ông chỉnh đàn và ông đầu bếp đã bị đếm hai lần, mỗi thứ tự một lần, nên chỉ có $56:2=28$ cặp. Với ba người, $8\cdot7\cdot6=336$ là số cách xếp có thứ tự, mỗi nhóm ba người bị đếm theo 6 thứ tự, nên còn 56 nhóm. Số nhóm $k$ người chọn từ 8 người viết là $\binom8k$, ở trường gọi là số tổ hợp chập $k$ của 8, và nhiều sách viết là $C_8^k$. Đếm từ phía bên kia cũng ra như vậy, vì chọn ba người ở nhà cũng nhiều cách như chọn ba người đi.

| Số người trên đò | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số câu chuyện trên 256 | 1 | 8 | 28 | 56 | 70 | 56 | 28 | 8 | 1 |

![Hình 3. Các cột của chuyến đò Chủ nhật. Cột đậm là những Chủ nhật mà bốn chiếc đệm không đủ.](figs/03-vi.svg)

Có hơn bốn người trong $56+28+8+1=93$ câu chuyện. Xác suất là $\tfrac{93}{256}$, khoảng 0,36. Vậy cứ ba Chủ nhật thì có hơn một lần ông phải đi mượn đệm.

Đến mùa đông, giả sử mỗi người trong tám người chỉ đi với xác suất $\tfrac13$. Khi ấy các câu chuyện không còn nặng bằng nhau. Câu chuyện có hai người đã chỉ rõ là đi, còn sáu người kia ở nhà, nặng $(\tfrac13)^2\cdot(\tfrac23)^6=\tfrac{64}{6561}$. Vẫn có 28 câu chuyện như thế, nên cột ở số 2 dài $28\cdot\tfrac{64}{6561}$, khoảng 0,27. Tổng quát, nếu có $n$ người và mỗi người đi với xác suất $p$ thì cột ở số $k$ là

$$\binom nk\,p^k(1-p)^{n-k}$$

Thừa số đầu cho biết có bao nhiêu câu chuyện, phần còn lại cho biết một câu chuyện nặng bao nhiêu.

## Buổi trưa đầu tiên

Bà thợ giặt không bao giờ báo trước trưa nào bà sẽ đi. Người lái đò muốn biết một điều khác: tính từ ngày mai, buổi trưa **đầu tiên** có mặt bà là buổi thứ mấy? Ta giả thiết là các buổi trưa của bà cũng độc lập với nhau.

Đó là buổi thứ nhất với xác suất $\tfrac12$. Muốn là buổi thứ hai thì bà phải ở nhà một buổi rồi mới đi: $\tfrac12\cdot\tfrac12=\tfrac14$. Buổi thứ ba thì $\tfrac18$. Cột sau dài bằng nửa cột trước, và không có cột cuối cùng, vì chẳng có buổi trưa nào muộn đến mức bà nhất định đã phải đi rồi.

Vô số cột như thế có xếp vừa vào xác suất 1 không? Hãy nghĩ đến một ổ bánh mì. Cột thứ nhất lấy nửa ổ, cột thứ hai lấy nửa phần còn lại, cứ thế mãi. Sau 10 buổi trưa, ổ bánh còn $\tfrac1{1024}$; sau $n$ buổi, còn $\tfrac1{2^n}$. Bạn nói ra mẩu vụn nhỏ đến đâu thì rồi phần còn lại cũng sẽ nhỏ hơn mẩu ấy. Vậy tất cả các cột gộp lại vừa đúng bằng 1, không còn phần nào dành cho chuyện bà không bao giờ đi.

![Hình 4. Các cột của buổi trưa đầu tiên, và ổ bánh mì đã cắt ra chúng. Mỗi cột lấy nửa phần còn lại.](figs/04-vi.svg)

Ổ bánh còn trả lời được câu hỏi. Muộn hơn buổi trưa thứ ba? Đó là phần còn lại sau ba nhát cắt, $\tfrac18$. Nếu thay $\tfrac12$ bằng một xác suất $p$ khác thì cột ở số $n$ dài $(1-p)^{n-1}p$: bà ở nhà $n-1$ buổi rồi mới đi. Sau $n$ buổi còn lại $(1-p)^n$, và phần này cũng tiến về 0, miễn là $p$ khác 0.

## Cầu thang không có chỗ bằng phẳng

Oliver vẫn chưa nguôi chuyện chiếc đệm. Nửa hành khách không có phần, cậu nghĩ, vì các số 0, 1, 2, 3 đứng cách xa nhau quá. Vậy cậu sẽ dựng một thứ mà ở đó các số không xa nhau nữa.

Cậu viết mọi phân số nằm giữa 0 và 1 thành một dãy, trước hết là mẫu số 2, rồi mẫu số 3, rồi 4, số nào đã có thì bỏ qua: $\tfrac12,\tfrac13,\tfrac23,\tfrac14,\tfrac34,\tfrac15$ và cứ thế tiếp tục. Phân số nào rồi cũng đến lượt. Sau đó cậu đợi bà thợ giặt. Nếu bà đi lần đầu vào buổi trưa thứ $n$ thì đọc phân số thứ $n$ trong dãy. Vậy $\tfrac12$ được cột dài $\tfrac12$, $\tfrac13$ được cột dài $\tfrac14$, $\tfrac23$ được cột dài $\tfrac18$, và đến cả $\tfrac{17}{40}$ cũng có một cột, tuy phải dùng kính lúp thật tốt mới thấy.

![Hình 5. Những cột dài nhất trong dãy của Oliver. Giữa hai chỗ bất kì vẫn còn vô số chỗ khác.](figs/05-vi.svg)

Giữa hai số bất kì từ 0 đến 1 luôn có một phân số, và tại mỗi phân số đường cong đều nhảy. Cho nên trong quãng từ 0 đến 1, cầu thang này không có lấy một chỗ bằng phẳng. Con số ấy có còn rời rạc không? Có. Các giá trị nằm trong một danh sách, và các cột cộng lại bằng 1, vì đó chính là những cột của bà thợ giặt. Ngày thường, nói *rời rạc* là người ta nghĩ đến những thứ nằm xa nhau. Trong toán học, **rời rạc nghĩa là liệt kê được các giá trị thành một danh sách**, còn chúng có thể nằm sát nhau đến đâu cũng được.

## Con tàu chỉ có một cột

Còn tàu dầu đèn của truyện 3.3 thì sao? Với xác suất $\tfrac14$, tàu vào đúng 4 giờ 10. Ở đó đường cong nhảy, nên ở đó có một cột dài $\tfrac14$. Sau đó đường cong đi lên suốt ba giờ mà không nhảy lần nào. Vậy không thời điểm nào khác có cột.

![Hình 6. Tàu dầu đèn. Tại 4 giờ 10 có một cột bằng một phần tư. Ba phần tư còn lại không thấy ở đâu cả.](figs/06-vi.svg)

Hay là tại ta tìm chưa kĩ? Cứ để ai đó viết một danh sách các thời điểm sau 4 giờ 10, dài bao nhiêu tùy ý, vô tận cũng được. Mỗi thời điểm trong đó có xác suất 0, mà cộng toàn số 0 thì vẫn được 0. Vậy không danh sách nào bắt được các chuyến tàu muộn. Độ trễ của tàu dầu đèn không rời rạc, và cột của con tàu này mới chỉ nói được một phần tư sự thật.

## Bốn cái tên

Có những dãy cột gặp nhiều đến nỗi người ta đặt tên cho chúng. Bạn đã gặp ba dãy. Dãy thứ tư thì đến chương 5 mới có lời giải thích.

| Tên | Đếm cái gì | Các cột |
|---|---|---|
| Bernoulli | riêng một người có đi hay không, 1 hoặc 0 | $p$ tại 1 và $1-p$ tại 0 |
| nhị thức | trong $n$ người có mấy người đi | $\binom nk p^k(1-p)^{n-k}$ tại $k$ |
| hình học | buổi trưa đầu tiên có mặt bà thợ giặt | $(1-p)^{n-1}p$ tại $n$ |
| Poisson | một việc hiếm, như số chiếc mũ rơi xuống nước trong một tháng | $e^{-\lambda}\dfrac{\lambda^k}{k!}$ tại $k$ |

Ở dòng cuối, $\lambda$ là một số dương, cho biết thường thì có khoảng bao nhiêu chiếc mũ rơi, còn $k!$ là tích $1\cdot2\cdots k$, với $0!=1$. Các cột này cộng lại cũng bằng 1, vì các số $\tfrac{\lambda^k}{k!}$ cộng lại bằng $e^\lambda$. Tổng ấy được chứng minh ở tập N1, còn ở đây ta tạm tin.

## Con đường đã đi

![Hình 7. Từ cầu thang tới các cột, và ba loại danh sách.](figs/07-vi.svg)

Nửa chiếc đệm còn lại nằm trong chòi. Oliver giữ lại, phòng khi có người tìm ra chỗ sai trong phép tính.

Nhưng người lái đò vẫn nhìn mãi bức hình con tàu. Ba phần tư số tàu dầu đèn vào sau 4 giờ 10. Tàu vào thật, ở bến nghe rõ tiếng chuông. Vậy mà sau 4 giờ 10 không một thời điểm nào có xác suất của riêng mình. Thế thì xác suất nằm ở đâu?

## Bí mật toán học

> Biến ngẫu nhiên $X$ là **rời rạc** nếu có một danh sách các số $x_1,x_2,x_3,\ldots$, hữu hạn hoặc vô hạn, sao cho
>
> $$\mathbb P(X=x_1)+\mathbb P(X=x_2)+\cdots=1.$$
>
> **Hàm khối xác suất** của $X$ là $p(x)=\mathbb P(X=x)$. Đó là bước nhảy của hàm phân phối $F$ tại $x$. Với mỗi tập hợp số $B$ có thể hỏi đến,
>
> $$\mathbb P(X\in B)=\sum_{x_i\in B}p(x_i),\qquad F(x)=\sum_{x_i\le x}p(x_i).$$
>
> Ngược lại, cho một danh sách số bất kì kèm các trọng số không âm có tổng bằng 1. Khi đó có một biến ngẫu nhiên rời rạc nhận các trọng số ấy làm hàm khối xác suất.

Cách đọc các kí hiệu: $\sum$ nghĩa là "cộng lại", và phía dưới ghi rõ cộng những gì: mọi cột có vị trí $x_i$ thuộc $B$, hoặc không quá $x$. Cộng theo thứ tự nào cũng được, vì không cột nào âm. Tổng thứ nhất đúng vì các câu chuyện ứng với những giá trị khác nhau thì không có gì chung, mà các tập hợp tách rời thì được phép cộng xác suất, kể cả khi có vô số tập hợp (truyện 1.3). Danh sách liệt kê được như thế, sách toán gọi là *đếm được*. Câu cuối cùng chính là chiếc hộp trà của truyện 3.2: rút một vị trí trong danh sách theo các trọng số ấy, rồi đọc số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Độ cao và bước nhảy | Chiếc đệm bị cắt đôi | Không lẫn "không quá $x$" với "đúng bằng $x$" |
| Hàm khối xác suất | Các bước nhảy rơi xuống sàn | Trả lời mọi câu hỏi bằng cách cộng cột |
| Đếm câu chuyện | Tám tấm vé Chủ nhật | Tìm các cột cho câu hỏi "có mấy người đi" |
| Vô số cột | Nửa phần còn lại của ổ bánh | Tính được tổng của một dãy không có số cuối |
| Rời rạc | Dãy phân số của Oliver | Có danh sách là đủ, không cần khoảng cách |
| Không rời rạc | Con tàu một cột | Biết khi nào các cột chưa nói hết |

## Thử nghĩ xem

1. Gieo hai con xúc xắc. Xác suất để hai số chênh nhau từ 3 trở lên là bao nhiêu?
2. Các cột tại $0,1,2,3,\ldots$ là $\tfrac23,\tfrac29,\tfrac2{27}$ và cứ thế, cột sau bằng một phần ba cột trước. Xác suất của "ít nhất 2" bằng bao nhiêu?
3. Cậu bé chỉ ghi độ trễ của tàu dầu đèn theo số giờ đã trọn: 0, 1, 2 hoặc 3. Con số của cậu có rời rạc không? Các cột là gì?

::: {.answers}
**Lời giải.** 1. Trong 36 cặp, có 6 cặp chênh nhau 3, 4 cặp chênh nhau 4 và 2 cặp chênh nhau 5. Được $\tfrac{12}{36}=\tfrac13$. 2. Đừng cộng phần vô tận phía sau. Hãy lấy 1 trừ hai cột đầu: $1-\tfrac23-\tfrac29=\tfrac19$. 3. Có, vì chỉ có bốn giá trị. Đến 5 giờ 10 một nửa số tàu đã vào, đến 6 giờ 10 là ba phần tư, đến 7 giờ 10 là tất cả. Một thời điểm đơn lẻ sau đó, như 5 giờ 10, có xác suất 0, nên xếp vào giờ nào cũng vậy. Các cột là $\tfrac12$ tại 0, $\tfrac14$ tại 1, $\tfrac14$ tại 2, còn tại 3 thì không có gì.
:::

## Ghi chú lịch sử

**Những chiếc cột cho một tai nạn hiếm.** Năm 1898, Ladislaus von Bortkiewicz cho in một cuốn sách về những sự kiện hiếm. Một bảng trong sách đếm số lính Phổ chết vì bị ngựa đá, ở mười bốn quân đoàn trong hai mươi năm, tức là 280 kết quả. Có 144 lần không ai chết, 91 lần có một người, 32 lần có hai người, 11 lần có ba người và hai lần có bốn người. Tổng cộng là 196 người, tức 0,7 cho mỗi kết quả. Các cột Poisson với $\lambda=0{,}7$, nhân với 280, là 139, 97, 34, 8 và 1. Mấy số này do chúng tôi tự tính. Tác giả thì cho mỗi quân đoàn một con số riêng, và dãy của ông là 143,1; 92,1; 33,8; 8,9 và 2,0.

*Nguồn: L. von Bortkiewicz, "Das Gesetz der kleinen Zahlen", Leipzig 1898, § 12, bản quét tại archive.org, đọc ngày 31 tháng 12 năm 2026.*
