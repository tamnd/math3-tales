---
title: Phép cộng có kèm phép nhân
form: 2
quote: "Tôi không bao giờ tính đắt. Tôi chỉ tạo dịp cho các hóa đơn làm quen với nhau."
by: "Chiếc máy tính tiền ở quán trà"
---

Chiếc máy tính tiền vốn được làm cho một ngân hàng, và chẳng ai báo cho máy biết rằng bây giờ máy làm việc cho một quán trà. Máy bằng đồng thau, có cái cần dài bằng cánh tay, và mỗi lần chỉ nhận đúng hai tờ hóa đơn. Vì thế Alice và Oliver cầm bốn tờ hóa đơn đứng trước máy, nghĩ rất lung. Trà và bánh mì nướng hết $1$ đồng, nửa đồng, một phần ba đồng và một phần tư đồng. Người giữ cốc là chủ quán, chủ chiếc ấm, và khổ một nỗi, cũng là chủ chiếc máy. Ông lấy làm tiếc lắm. "Máy cộng trước," ông nói, "rồi máy tự thưởng cho mình. Nhưng hai cháu được chọn đưa tờ nào vào trước."

Thứ tự nào rẻ nhất?

## Chiếc máy tự thưởng

Đưa hai tờ hóa đơn $a$ và $b$ vào máy rồi kéo cần. Một tờ mới chui ra, ghi tổng của hai số, cộng thêm cả tích của chúng:

$$
a+b+ab
$$

Hai tờ $1$ và $\frac12$ trở thành $1+\frac12+\frac12=2$. Tờ mới nằm vào chỗ các tờ còn lại, rồi máy lại nhận hai tờ, hai tờ nào cũng được. Sau ba lần kéo còn lại một tờ, và đó là số tiền phải trả. Nếu không có máy thì bốn tờ cộng lại chỉ là $\frac{25}{12}$ đồng, hơn hai đồng một chút.

![Hình 1. Máy nhận hai tờ a và b, trả lại một tờ ghi cả tổng lẫn tích.](figs/01-vi.svg)

Lần kéo thứ nhất có $6$ cặp để chọn, lần thứ hai có $3$, lần thứ ba có $1$, tất cả là $18$ thứ tự. Bạn hãy lấy bút chì và thử hai thứ tự thật khác nhau. Thứ tự nào rẻ hơn?

Oliver đã suy nghĩ kỹ. Hóa đơn đắt lên là do cái tích, mà tích thì nhỏ khi cả hai tờ đều nhỏ. Vậy theo cậu nên đưa những tờ nhỏ vào trước. Alice chọn cách ngược lại, những tờ lớn vào trước, để phần đắt nhất qua cho nhanh.

| Thứ tự | Phần thêm lần 1 | Phần thêm lần 2 | Phần thêm lần 3 | Tờ cuối |
|---|---:|---:|---:|---:|
| Alice: $1$ với $\frac12$, rồi $\frac13$, rồi $\frac14$ | $\frac12$ | $\frac23$ | $\frac34$ | $4$ |
| Oliver: $\frac13$ với $\frac14$, rồi $\frac12$, rồi $1$ | $\frac1{12}$ | $\frac13$ | $\frac32$ | $4$ |

Oliver mở đầu tuyệt vời, phần thêm chỉ có một phần mười hai. Nhưng đến lần kéo thứ ba, máy đòi lại đủ những gì đã bỏ sót ở lần thứ nhất. Trong cả hai hàng, các phần thêm cộng lại đều là $\frac{23}{12}$, và $\frac{25}{12}+\frac{23}{12}=4$. Một ông khách đang xếp hàng bảo họ đưa hóa đơn vào lộn ngược. Họ cũng thử luôn, và vẫn là $4$.

![Hình 2. Hai thứ tự. Các tờ trên đường đi thì khác nhau, còn tờ cuối lần nào cũng là 4.](figs/02-vi.svg)

## Cái góc còn thiếu

Nếu những con đường khác nhau luôn dẫn đến cùng một chỗ, thì trên mọi con đường ấy phải có một điều gì đó đứng yên. Nhưng là điều gì? Tổng các hóa đơn không đứng yên, vì tổng đi từ $\frac{25}{12}$ đến $4$. Tích cũng không, vì lúc đầu tích là $\frac1{24}$.

Alice vẽ tờ hóa đơn mới. Một tích là diện tích của một hình chữ nhật, vậy $ab$ là hình chữ nhật có hai cạnh $a$ và $b$. Số $a$ là một dải dài $a$ và rộng $1$, và $b$ cũng là một dải như thế. Cô đẩy ba mảnh lại gần nhau. Chúng gần như làm thành một hình chữ nhật lớn, có hai cạnh $a+1$ và $b+1$. Chỉ thiếu một góc, là hình vuông cạnh $1$.

![Hình 3. Ba mảnh a, b và ab, vẽ cho hai tờ 2 và 1/3. Thêm góc 1 thì được hình chữ nhật có hai cạnh 3 và 4/3. Hình ấy có diện tích 4, và khi bỏ góc ra thì còn 3.](figs/03-vi.svg)

Vậy ta bù cái góc ấy vào:

$$
a+b+ab+1=(a+1)(b+1)
$$

Chiếc máy kỳ quặc làm việc ấy suốt cả ngày. Máy cho mỗi tờ hóa đơn vay một đồng rồi nhân hai số lại. Sau đó máy bớt một đồng ở kết quả, phần còn lại in thành tờ mới. Vậy tờ mới không còn đồng vay nào, và đến lần kéo sau lại phải vay. Nếu ta nhìn mỗi tờ hóa đơn cùng với đồng vay của tờ ấy, thì máy chỉ làm phép nhân. Mà trong một tích, thứ tự không ảnh hưởng gì.

Ta kiểm tra điều đó trên thứ tự của Alice. Ở cột cuối, mỗi tờ trên quầy được cộng một đồng vay, rồi ta nhân tất cả lại.

| Trên quầy | Tổng | Tích | Tích khi mỗi tờ vay thêm một đồng |
|---|---:|---:|---|
| $1;\frac12;\frac13;\frac14$ | $\frac{25}{12}$ | $\frac1{24}$ | $2\cdot\frac32\cdot\frac43\cdot\frac54=5$ |
| $2;\frac13;\frac14$ | $\frac{31}{12}$ | $\frac16$ | $3\cdot\frac43\cdot\frac54=5$ |
| $3;\frac14$ | $\frac{13}4$ | $\frac34$ | $4\cdot\frac54=5$ |
| $4$ | $4$ | $4$ | $5$ |

Chỉ có cột cuối đứng yên. Một đại lượng mà không nước đi hợp lệ nào làm thay đổi được gọi là một **bất biến**. Bất biến này bị ẩn đi, vì chẳng ai ghi đồng tiền vay lên hóa đơn. Cuối cùng còn lại một tờ $x$, và $x+1=5$. Vậy tờ ấy là $4$, trong cả $18$ thứ tự, và không có thứ tự rẻ hơn nào đang chờ ở đâu cả.

::: {.verse}
**Chiếc máy tham lam**

| Hai tờ vào, một tờ ra,
| Cộng thêm cả tích, thế là tờ to.
| Đổi đi đổi lại thử dò,
| Vẫn là bốn chẵn, nào cho bớt gì.
| Mỗi tờ vay một đồng đi,
| Nhân vào ra tích, tích thì đứng yên.
| Xong xuôi trả một đồng tiền,
| Năm còn đúng bốn, khỏi phiền tính thêm.
:::

## Mười tờ hóa đơn, không cần bút chì

Bây giờ hãy nhìn lại tích $2\cdot\frac32\cdot\frac43\cdot\frac54$. Ở mỗi phân số, tử số giản ước với mẫu số của phân số đứng sau. Chỉ còn lại tử số cuối cùng, là $5$. Nếu có thêm các tờ $\frac15$, $\frac16$, cứ thế đến $\frac1{10}$, thì tích leo lên đến $11$, và tờ cuối cùng là $10$.

![Hình 4. Ta bắt đầu từ 1, khi chưa có tờ nào. Mỗi tờ hóa đơn cùng với đồng vay đưa tích lên một bậc: 2, rồi 3, 4 và 5.](figs/04-vi.svg)

Vậy ai đưa vào $1;\frac12;\frac13;\dots;\frac1n$ thì phải trả $n$ đồng. Với mười tờ thì có hơn hai tỉ rưỡi thứ tự, và ta chưa phải thử một thứ tự nào.

## Khi thứ tự quan trọng

Với máy nào cũng thế ư? Quán bên cạnh có một chiếc máy công bằng. Máy nhận hai tờ và trả lại số nằm chính giữa, tức là nửa tổng của chúng. Ta đưa vào $1$, $2$ và $3$.

| Lần kéo thứ nhất | Tờ mới | Lần thứ hai gộp với | Tờ cuối |
|---|---:|---:|---:|
| $1$ và $2$ | $1\frac12$ | $3$ | $2\frac14$ |
| $1$ và $3$ | $2$ | $2$ | $2$ |
| $2$ và $3$ | $2\frac12$ | $1$ | $1\frac34$ |

![Hình 5. Chiếc máy công bằng với ba tờ 1, 2, 3. Ba thứ tự dẫn đến ba kết quả khác nhau.](figs/05-vi.svg)

Ở đây có ba kết quả. Vậy chẳng có đại lượng ẩn nào định sẵn tờ cuối cùng, và ta khỏi cần đi tìm. Đó là một phép thử đầu tiên rất tốt: lấy một trường hợp nhỏ và chơi theo hai thứ tự. Nếu hai kết quả khác nhau thì thứ tự quan trọng, và ta phải nghĩ xem thứ tự nào tốt nhất. Nếu hai kết quả giống nhau thì chưa chứng minh được gì, nhưng đó là dấu hiệu cho thấy có thể có một tổng hoặc một tích ẩn.

Làm sao tìm ra đại lượng ấy? Đồng vay đã biến mỗi tờ $x$ thành $x+1$. Với một chiếc máy khác thì có thể phải biến đổi cách khác, nên ta đặt cho việc ấy một cái tên: mỗi số $x$ mặc một chiếc *áo*. Khi đã mặc áo thì các số chỉ làm một việc đơn giản: cộng lại hoặc nhân với nhau. Có một gợi ý là con số không làm thay đổi gì. Ở chiếc máy của ta, tờ ghi số $0$ không làm thay đổi gì, vì $a+0+0=a$. Trong phép nhân, số không làm thay đổi gì là $1$. Vậy chiếc áo phải biến số $0$ thành số $1$, và $x+1$ là chiếc áo đơn giản nhất làm được việc ấy.

| Quy tắc biến $a$ và $b$ thành | Áo của $x$ | Các áo được |
|---|---|---|
| $a+b$ | không cần | cộng lại |
| $ab$ | không cần | nhân với nhau |
| $a+b+ab$ | $x+1$ | nhân với nhau |
| $\frac{ab}{a+b}$ | $\frac1x$ | cộng lại |

Hàng cuối có mặt trong mọi phòng tắm. Một vòi làm đầy bồn trong $3$ giờ, một vòi khác trong $6$ giờ. Mở cả hai vòi thì mất bao lâu? Ta không cộng được số giờ. Nhưng trong một giờ, vòi thứ nhất làm đầy $\frac13$ bồn, vòi thứ hai làm đầy $\frac16$ bồn. Cộng lại là $\frac12$ bồn, vậy hai vòi cần $2$ giờ, và đúng là $\frac{3\cdot6}{3+6}=2$. Số giờ thì khó gộp, còn phần bồn đầy trong một giờ thì chỉ việc cộng. Vì thế áo của $x$ là $\frac1x$, và chiếc áo ấy vừa với mọi $a$ và $b$, vì $\frac1a+\frac1b=\frac{a+b}{ab}$. Gợi ý lúc nãy không giúp được ở đây, vì với quy tắc này, con số nào gộp vào cũng làm thay đổi. Điều giúp được là hỏi xem các con số có nghĩa là gì.

![Hình 6. Hai vòi nước. Phần bồn đầy trong một giờ thì cộng được: một phần ba với một phần sáu là một nửa.](figs/06-vi.svg)

## Con đường đã đi

Họ trả bốn đồng, chiếc máy rung chuông và thò ngăn kéo ra như thè lưỡi. Oliver hỏi đã bao giờ máy bớt cho ai một đồng chưa. Chỉ một lần, người giữ cốc đáp, khi có người đưa vào một tờ hóa đơn ghi số $0$, và máy giận cả tuần.

![Hình 7. Từ chiếc máy tham lam đến chiếc áo vừa vặn.](figs/07-vi.svg)

::: {.verse}
**Hai vòi nước**

| Vòi này ba tiếng đầy bồn,
| Vòi kia sáu tiếng, nước dồn nhẩn nha.
| Cộng giờ ra chín đấy à?
| Hai vòi cùng mở phải là bớt lâu.
| Một giờ nước đổ bao sâu?
| Phần ba, phần sáu, gộp nhau nửa phần.
| Hai giờ nước ngập trong ngần,
| Mỗi giờ được nửa, hai lần là xong.
:::

Trên đường ra, họ đi ngang quầy của Edmund & Sons, nơi người ta tặng đèn làm giải thưởng. Trên mặt quầy có một chiếc hộp dẹt với mười lăm viên vuông đánh số và một ô trống. Mọi thứ trong hộp đều đúng thứ tự, trừ viên $14$ và viên $15$ đã đổi chỗ cho nhau. Ai xếp lại đúng thì được một chiếc đèn, tấm bảng ghi như vậy. Chỉ có hai viên! Việc đó thì mất bao lâu?

## Bí mật toán học

> **Nếu một quy tắc cho hai số trở thành phép cộng hoặc phép nhân ngay khi mỗi số mặc đúng chiếc áo của mình, thì tổng hoặc tích của mọi chiếc áo là một bất biến. Nếu thêm nữa, hai số khác nhau không bao giờ mặc áo giống nhau, thì nhìn áo là biết số cuối cùng, và kết quả không phụ thuộc vào thứ tự.**

Với chiếc máy tham lam, chiếc áo là $x+1$, và ai biết $x+1$ thì biết $x$. Gọi các tờ hóa đơn là $x_1,x_2,\dots,x_n$ và tờ cuối cùng là $x$. Khi ấy

$$
x+1=(x_1+1)(x_2+1)\cdots(x_n+1)
$$

Ta đọc như sau: cho mỗi tờ thêm một đồng, nhân tất cả lại, rồi cuối cùng lấy về một đồng. Dấu ba chấm nghĩa là tích cứ tiếp tục như thế cho đến tờ cuối. Với $1;\frac12;\dots;\frac1n$, cả tích là

$$
\frac21\cdot\frac32\cdot\frac43\cdots\frac{n+1}n=n+1
$$

Mỗi tử số được giản ước với mẫu số bằng nó ở phân số sau, và chỉ còn lại $n+1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích ẩn | Hình chữ nhật thiếu một góc | Nhận ra phép nhân ẩn trong $a+b+ab$ |
| Áo của một số | Mỗi tờ hóa đơn vay một đồng | Biến một quy tắc lạ thành quy tắc đơn giản |
| Số không làm thay đổi gì | Tờ hóa đơn ghi số $0$ | Đoán ra chiếc áo |
| Thử hai thứ tự | Chiếc máy công bằng với ba kết quả | Sớm biết thứ tự có quan trọng hay không |
| Tính phần thay vì tính giờ | Hai vòi nước và một chiếc bồn | Gộp những thứ không cộng trực tiếp được |

## Thử nghĩ xem

1. Chiếc máy tham lam nhận ba tờ $1$, $2$ và $3$. Tờ cuối cùng ghi bao nhiêu? Hãy nói trước khi kéo cần.
2. Cứ đến thứ Hai hằng tuần, máy vui tính hơn và trả lại $a+b-ab$. Bây giờ chiếc áo nào vừa? Và $\frac12$, $\frac13$, $\frac14$ trở thành bao nhiêu?
3. Trên một mẩu giấy có ba số $3$, $4$ và $12$. Mỗi nước đi, ta xóa hai số $a$ và $b$ rồi viết thay vào $\frac35a-\frac45b$ và $\frac45a+\frac35b$. Có bao giờ được $4$, $6$ và $12$ không? Hãy bình phương các số rồi cộng lại.

::: {.answers}
**Lời giải.**

1. $2\cdot3\cdot4=24$, bỏ đồng vay đi thì còn $23$.
2. Chiếc áo là $1-x$, vì $1-(a+b-ab)=(1-a)(1-b)$. Vậy $\frac12\cdot\frac23\cdot\frac34=\frac14$, và tờ cuối cùng ghi $1-\frac14=\frac34$.
3. Không. Hai bình phương mới có tổng bằng tổng hai bình phương cũ. Với $3$ và $4$, hai số mới là $-\frac75$ và $\frac{24}5$, và $\frac{49}{25}+\frac{576}{25}=25=9+16$. Trong trường hợp tổng quát, các số hạng chứa $ab$ triệt tiêu, và $\frac9{25}+\frac{16}{25}=1$. Vậy tổng ba bình phương luôn là $9+16+144=169$. Với $4$, $6$, $12$ thì tổng ấy phải là $16+36+144=196$.
:::

## Ghi chú lịch sử

**Chiếc áo cho phép nhân.** Năm 1614, John Napier cho in một cuốn sách có nhan đề *Mirifici logarithmorum canonis descriptio*. Trong lời tựa, ông than rằng không có gì phiền cho người tính toán bằng những phép nhân và phép chia các số lớn. Vì vậy ông đặt vào chỗ của chúng những số khác, làm được cùng một việc mà chỉ cần cộng và trừ. Ông gọi chúng là lôgarit. Năm 1616, cuốn sách ra bản tiếng Anh do Edward Wright dịch. Ở đây mỗi số cũng mặc một chiếc áo, và phép nhân trở thành phép cộng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Napier", MacTutor History of Mathematics Archive, Đại học St Andrews.*
