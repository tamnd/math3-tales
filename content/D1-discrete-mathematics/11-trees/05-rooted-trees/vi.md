---
title: Cái cây câu hỏi
form: 2
quote: "Có, đèn nhà tôi đang sáng. Sáng vì cậu vừa gọi điện thoại đấy."
by: "Ông trưởng đảo Arn, lúc bốn giờ mười lăm phút sáng"
---

Oliver gọi điện thoại cho các đảo theo thứ tự bảng chữ cái, vì lúc bốn giờ mười lăm phút sáng, đó là thứ tự duy nhất mà cậu còn thuộc. Đêm ấy cậu trực ở nhà máy điện trên đảo Fyr. Đảo Gor báo sang là bị tối, chắc đâu đó trong lưới có một cầu chì vừa nổ. Thế là cậu hỏi Arn xem đèn còn sáng không. Rồi cậu hỏi Bor. Đến bốn rưỡi, cậu đã dựng bốn ông trưởng đảo dậy khỏi giường, nhà ông nào đèn cũng sáng, và cậu vẫn chẳng biết thêm điều gì.

Bà Dallisk xách đèn bão bước vào, nhưng không đến chỗ điện thoại. Bà đến bên bức tường, nơi có một bảng nhỏ treo từ hôm mắc xong tấm lưới.

| Đảo | Arn | Bor | Cal | Dun | Eld | Gor |
|---|---|---|---|---|---|---|
| Nhận điện từ | Bor | Eld | Fyr | Eld | Fyr | Fyr |

"Gor nhận điện từ Fyr," bà nói, "mà ở Fyr đèn đang sáng." Chỗ hỏng nằm giữa hai đảo này, và giữa hai đảo chỉ có một sợi cáp.

## Tấm lưới treo vào một hòn đảo

Vì sao lại có được một bảng như thế? Tấm lưới cáp là một cây: liền một mảng và không có vòng. Bây giờ hãy chọn một hòn đảo. Ở đây ta chọn Fyr, vì điện được làm ra ở đó. Cầm lấy Fyr, nhấc lên, và để mọi đảo khác treo lủng lẳng bên dưới.

![Hình 1. Cùng một tấm lưới. Bên trái là khi nằm trên biển, bên phải là khi treo vào Fyr.](figs/01-vi.svg)

Chấm được chọn gọi là **gốc**, và tấm lưới bây giờ là một **cây có gốc**. Gốc lại ở trên cùng, ngược hẳn với cây ngoài vườn. Trong một cây, giữa hai đảo có đúng một lối đi (truyện 11.1). Do đó từ mỗi đảo có đúng một lối lên đến Fyr. Đảo đầu tiên gặp trên lối ấy gọi là **cha** của đảo ta đang đứng. Những đảo treo ngay dưới một đảo gọi là các **con** của đảo ấy. Số sợi cáp phải đi qua để lên đến gốc gọi là **độ sâu**. Cal, Eld và Gor có độ sâu $1$, Bor và Dun có độ sâu $2$, còn Arn có độ sâu $3$. Fyr có độ sâu $0$ và không có cha, vì Fyr tự làm ra điện.

Cái bảng trên tường chính là bảng ghi cha của từng đảo. Bảng có sáu cột, mỗi cột là một sợi cáp, nên chỉ cần bảng này là vẽ lại được cả tấm lưới. Máy tính cũng cất một cây theo cách ấy. Các thư mục trên đĩa là một ví dụ: thư mục nào cũng nằm trong một thư mục khác, trừ thư mục đầu tiên.

Bản thân tấm lưới không có sẵn gốc, gốc ở đâu là do ta chọn. Nếu bánh xe thủy triều đặt ở Arn thì vẫn sáu sợi cáp ấy sẽ treo theo kiểu khác, Bor sẽ nhận điện từ Arn, còn Cal và Gor sẽ có độ sâu $4$.

![Hình 2. Vẫn tấm lưới ấy, treo vào Arn.](figs/02-vi.svg)

Còn nếu sợi cáp giữa Eld và Fyr hỏng thì sao? Khi ấy Eld tối, và mọi thứ treo dưới Eld cũng tối: Bor, Dun và Arn. Vì thế, nếu có một sợi hỏng và Arn bị tối, ta cứ hỏi ngược lên. Bor tối, Eld tối, Fyr sáng. Chỗ hỏng nằm giữa đảo tối cuối cùng và đảo sáng đầu tiên, và số lần gọi không nhiều hơn độ sâu của Arn.

![Hình 3. Sợi cáp từ E đến F hỏng. Các đảo tối là những đảo treo bên dưới sợi ấy.](figs/03-vi.svg)

::: {.verse}
**Hỏi ngược lên**

| Muốn tìm chỗ đứt của dây,
| Hỏi từ đảo tối, từ đây lên dần.
| Đảo đầu tiên sáng, dừng chân:
| Hỏng ngay dưới đó, chẳng cần hỏi thêm.
:::

## "Có" sang trái, "không" sang phải

Phải đợi chuyến tàu sớm nhất mới có cầu chì mới. Trong lúc chờ chẳng có việc gì làm, bà Dallisk bảo bà đang nghĩ đến một trong bảy hòn đảo. Bà sẽ trả lời thật, nhưng chỉ nói "có" hoặc "không". Cần bao nhiêu câu hỏi để biết chắc đó là đảo nào?

Oliver hỏi y như lúc gọi điện thoại. Arn phải không? Bor phải không? Nếu không may, cậu sẽ nghe sáu lần "không" rồi mới biết đó là Gor. Alice hỏi kiểu khác: tên đảo có đứng trước Eld trong bảng chữ cái không? Nếu "có" thì còn bốn đảo, nếu "không" thì còn ba. Rồi cô lại cắt phần còn lại.

![Hình 4. Hai kế hoạch hỏi cho bảy hòn đảo. "Có" thì xuống bên trái, "không" thì xuống bên phải. "A?" nghĩa là: đảo A phải không? "< E" nghĩa là: tên đứng trước E phải không?](figs/04-vi.svg)

Một kế hoạch hỏi như thế là một cây có gốc. Câu hỏi đầu tiên là gốc, còn các hòn đảo nằm ở những chỗ không còn gì treo bên dưới, tức là ở các **lá**. Mỗi chấm có nhiều nhất hai con, và con nào ở bên trái, con nào ở bên phải là chuyện quan trọng, vì "có" khác với "không". Cây loại này gọi là **cây nhị phân**.

Có hai con số dễ lẫn với nhau. Một là số câu hỏi ghi trên kế hoạch. Hai là số câu mà bà Dallisk thật sự nghe hỏi, vì mỗi lần chơi ta chỉ đi một lối từ gốc xuống một lá. Mỗi câu hỏi trên lối ấy ta gọi là một **lượt hỏi**.

Hai kế hoạch có số câu hỏi bằng nhau: sáu câu. Đó không phải tình cờ. Lúc đầu cả bảy đảo nằm trong một đống, và mỗi câu hỏi trong kế hoạch cắt một đống làm hai. Cuối cùng có bảy đống, mỗi đống một đảo. Từ một đống thành bảy đống thì phải cắt sáu lần, cắt theo thứ tự nào cũng vậy. Thế nên số lá của một kế hoạch bao giờ cũng hơn số câu hỏi của nó đúng một đơn vị. Cũng vì lẽ ấy mà một giải đấu loại trực tiếp có tám người thì có bảy trận: mỗi trận cho một người về nhà, và phải có bảy người về.

Khác nhau là ở lối dài nhất. Oliver có khi cần đến sáu lượt, còn Alice không bao giờ cần quá ba lượt.

## Hai mươi câu hỏi

"Bây giờ bác nghĩ một số nguyên từ một đến một triệu," bà Dallisk nói. "Bác cược là hai cháu tìm ra được trong hai mươi lượt." Oliver đem bữa sáng của mình ra cược là không thể được. Cậu nghĩ một triệu thì hơi nhiều cho hai mươi câu hỏi, dù hỏi khôn đến mấy. Bạn thử đoán trước khi đọc tiếp nhé. Ai sẽ thắng bữa sáng?

Trước hết hãy đếm xem một kế hoạch có thể có bao nhiêu lá, nếu không lối nào dài quá một số lượt cho trước. Chưa có lượt nào thì có một lá. Thêm một lượt thì mỗi lá thành nhiều nhất hai lá, nên số lá nhiều nhất là gấp đôi.

| Số lượt hỏi | 0 | 1 | 2 | 3 | 10 | 19 | 20 |
|---|--:|--:|--:|--:|--:|--:|--:|
| Số lá nhiều nhất | 1 | 2 | 4 | 8 | 1024 | 524 288 | 1 048 576 |

Sau $d$ lượt có nhiều nhất $2^d$ lá. Nếu hai số cùng đi đến một lá thì mọi câu trả lời cho hai số ấy đều giống nhau, và chẳng ai biết bà đang nghĩ đến số nào. Mỗi số cần một lá riêng, nên mười chín lượt là quá ít cho một triệu số, dù hỏi khôn đến mấy.

![Hình 5. Thêm một lượt hỏi thì số lá nhiều nhất là gấp đôi. Sau bốn lượt có nhiều nhất mười sáu lá.](figs/05-vi.svg)

Hai mươi lượt thì đủ lá. Nhưng có kế hoạch nào làm được việc ấy không? Phải chia đôi. *Số ấy có lớn hơn 500 000 không?* Trả lời thế nào thì cũng còn lại 500 000 số. Nếu đống có số lẻ thì cắt cho đều nhất có thể, và cứ tính là mình phải nhận nửa lớn hơn. Khi ấy đống số nhỏ dần như sau:

$$\begin{gathered}1\,000\,000,\ 500\,000,\ 250\,000,\ 125\,000,\ 62\,500,\\ 31\,250,\ 15\,625,\ 7813,\ 3907,\ 1954,\ 977,\\ 489,\ 245,\ 123,\ 62,\ 31,\ 16,\ 8,\ 4,\ 2,\ 1.\end{gathered}$$

Sau số đầu tiên còn hai mươi số nữa, nên sau hai mươi lượt chỉ còn lại một số. Cách tìm này gọi là **tìm kiếm nhị phân**. Với số lượng khác cũng làm được như thế: một đống có nhiều nhất $2^d$ thứ, chia đôi thì còn nhiều nhất $2^{d-1}$, cứ thế cho đến khi còn $1$. Do đó $d$ lượt đủ cho $N$ thứ khi và chỉ khi $2^d$ không nhỏ hơn $N$.

Alice hỏi số ấy có lớn hơn 500 000 không. Không, bà Dallisk đáp. Lớn hơn 250 000? Không. Bà đáp "không" hai mươi lần, lần nào giọng cũng điềm nhiên như thế, và sau lần thứ hai mươi thì chắc chắn số của bà là số 1. Bữa sáng thuộc về bà Dallisk. Oliver tái mặt. *Số 1 phải không?* đáng lẽ là câu hỏi đầu tiên của cậu.

Hỏi thế thì cậu tìm ra ngay, mà kế hoạch của cậu vẫn là một kế hoạch dở. Sau câu "số 1 phải không?", trả lời "không" thì còn 999 999 số, và đó là câu trả lời cho mọi số trừ một. Một kế hoạch phải tốt cho bất cứ số nào bà Dallisk có thể nghĩ đến, và muốn vậy thì câu hỏi hay nhất là câu mà trả lời thế nào cũng còn lại chừng bằng nhau.

::: {.verse}
**Câu hỏi hay**

| Đoán liều một số mà chơi,
| Trật rồi, cả đống vẫn ngồi đó thôi.
| Mỗi câu cắt đống làm đôi,
| Hai mươi câu đủ để lôi số về.
:::

## Ba sợi thừng

Cách đếm lá ấy còn cho biết một điều về việc sắp thứ tự. Bà Dallisk lấy trong túi ra ba sợi thừng. Trông chúng giống nhau, nhưng không có hai sợi nào nặng bằng nhau. Trên chiếc cân đĩa, bà so được hai sợi với nhau, và cân chỉ cho biết sợi nào nhẹ hơn. Phải cân mấy lần để xếp được ba sợi từ nhẹ đến nặng? Oliver bảo hai lần: sợi thứ nhất với sợi thứ hai, rồi sợi thứ hai với sợi thứ ba.

Có khi như thế là đủ. Nếu P nhẹ hơn Q và Q nhẹ hơn R thì mọi chuyện rõ ràng. Nhưng nếu P nhẹ hơn Q mà R cũng nhẹ hơn Q thì không biết P và R sợi nào nhẹ hơn. Chuyện này không tránh được. Có $3\cdot 2\cdot 1=6$ thứ tự có thể xảy ra, mà cân hai lần thì có nhiều nhất bốn lá. Cân ba lần thì có đến tám lá, và hình 6 vẽ một kế hoạch làm được việc ấy.

![Hình 6. Kế hoạch cân ba sợi thừng P, Q và R. Dấu < nghĩa là nhẹ hơn. Ở các lá là sáu thứ tự, từ nhẹ đến nặng.](figs/06-vi.svg)

Với $n$ sợi thừng có $n!=n\cdots 2\cdot 1$ thứ tự. Một kế hoạch xếp được chúng bằng nhiều nhất $d$ lần cân phải có một lá cho mỗi thứ tự, nên $2^d$ không được nhỏ hơn $n!$. Nhưng đủ lá chưa có nghĩa là đã có kế hoạch. Bốn sợi thừng có $24$ thứ tự. Cân bốn lần thì có nhiều nhất $16$ lá, chưa đủ, còn cân năm lần thì có đến $32$. Năm lần có thật sự đủ không? Đủ: xếp thứ tự hai sợi, rồi xếp hai sợi kia, hết hai lần cân. Sau đó gộp hai cặp lại, mỗi lần so hai sợi đứng đầu và lấy ra sợi nhẹ hơn. Việc này cần nhiều nhất ba lần cân nữa.

## Có bao nhiêu kế hoạch?

Có thể tìm kế hoạch tốt cho bảy hòn đảo bằng cách xem hết mọi kế hoạch không? Ta chỉ cho phép những câu hỏi kiểu của Alice: "tên có đứng trước đảo kia không?". Khi ấy ở các lá, các đảo đứng theo thứ tự bảng chữ cái, nên chỉ cần biết các câu hỏi nằm ở đâu là biết cả kế hoạch. Với một câu hỏi thì có một kế hoạch. Với hai câu thì có hai, vì câu thứ hai có thể đến sau "có" hoặc sau "không". Với ba câu thì có năm.

![Hình 7. Năm kế hoạch có ba câu hỏi. "Có" sang trái, "không" sang phải. Hình chỉ vẽ các câu hỏi, không vẽ các lá.](figs/07-vi.svg)

Muốn đếm mà không phải vẽ thì nhìn vào gốc. Gốc dùng một câu hỏi. Những câu còn lại chia cho bên trái và bên phải. Mỗi bên là một kế hoạch nhỏ hơn, hoặc để trống, và để trống tính là một cách. Với bốn câu hỏi thì còn ba câu để chia:

| Trái | Phải | Số kế hoạch |
|---:|---:|---|
| 0 | 3 | $1\cdot 5=5$ |
| 1 | 2 | $1\cdot 2=2$ |
| 2 | 1 | $2\cdot 1=2$ |
| 3 | 0 | $5\cdot 1=5$ |

Tất cả có $5+2+2+5=14$ kế hoạch. Từ $1,1,2,5,14$, cũng bằng cách ấy, ta tính được $42$, rồi $132$. Bảy hòn đảo cần sáu câu hỏi, nên phải xem đến $132$ kế hoạch, và cách chia đôi giúp ta khỏi mất công ấy. Những số này gọi là các **số Catalan**. Công thức trong khung bên dưới cho ngay từng số. Phần chứng minh thuộc về chương 7.

## Con đường đã đi

![Hình 8. Con đường của câu chuyện này.](figs/08-vi.svg)

Bảy giờ, tàu chở cầu chì đến, Gor sáng đèn, và Oliver được trả lại bữa sáng, vì bà Dallisk bảo trước tám giờ bà chẳng ăn gì bao giờ. Rồi cậu lại nhìn cái bảng trên tường. Bảng ấy ghi một tấm lưới. Cậu đã thấy có thể treo tấm lưới ấy vào bất cứ đảo nào trong bảy đảo. Nhưng nếu cáp được mắc ở đâu cũng được thì bảy hòn đảo có bao nhiêu tấm lưới khác nhau?

## Bí mật toán học

> **Cây có gốc** là một cây có một đỉnh $r$ được chọn, gọi là **gốc**. **Cha** của một đỉnh $v\neq r$ là đỉnh đứng ngay sau $v$ trên đường đi đơn từ $v$ đến $r$, và $v$ là một **con** của cha mình. **Độ sâu** của $v$ là số cạnh của đường đi ấy.
>
> **Cây nhị phân** hoặc là rỗng, hoặc gồm một gốc với một cây con bên trái và một cây con bên phải, cả hai đều là cây nhị phân. (Chỉ riêng ở đây ta cho phép cây rỗng để dễ đếm. Theo nghĩa của truyện 11.1 thì đó không phải là cây.)
>
> Ở độ sâu $d$, một cây nhị phân có nhiều nhất $2^d$ đỉnh.
>
> Trong một cây nhị phân mà mỗi đỉnh có $0$ hoặc $2$ con, số lá (đỉnh không có con) hơn số đỉnh có con đúng một đơn vị.
>
> Có một kế hoạch gồm các câu hỏi "có" hay "không" tìm được bất kỳ thứ nào trong $N$ thứ trong nhiều nhất $d$ lượt hỏi khi và chỉ khi $2^d\ge N$. Muốn sắp xếp $n$ thứ bằng cách so từng cặp, với nhiều nhất $d$ lần so, thì phải có $2^d\ge n!$.
>
> Gọi $b_n$ là số cây nhị phân có $n$ đỉnh. Khi đó $b_0=1$, và với $n\ge 1$
>
> $$b_n=b_0b_{n-1}+b_1b_{n-2}+\dots+b_{n-1}b_0=\frac{1}{n+1}\binom{2n}{n}.$$

Đọc $b_kb_{n-1-k}$ là "$k$ đỉnh bên trái, các đỉnh còn lại bên phải". Dấu $\binom{2n}{n}$ là số cách chọn $n$ thứ trong $2n$ thứ, tức số tổ hợp chập $n$ của $2n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gốc, cha, con | Tấm lưới nhấc lên ở Fyr | Biết ai phụ thuộc vào ai |
| Bảng ghi cha | Cái bảng trên tường | Cất cả một cây trong một hàng |
| Cây nhị phân | "Có" sang trái, "không" sang phải | Một kế hoạch hỏi |
| Số lá hơn số câu hỏi trên kế hoạch một đơn vị | Những đống bị cắt làm hai | Đếm số trận của một giải đấu |
| Sau $d$ lượt có nhiều nhất $2^d$ lá | Mỗi số trong một triệu số có một lá | Chứng tỏ không kế hoạch nào tốt hơn |
| Chia đôi | Bà Dallisk đáp "không" hai mươi lần | Tìm một thứ giữa rất nhiều thứ |
| Số Catalan | Tách ở gốc | Đếm các kế hoạch |

## Thử nghĩ xem

1. Alice cần ba lượt hỏi cho bảy hòn đảo. Ba lượt có đủ cho tám đảo, và cho chín đảo không?
2. Nếu bà Dallisk được phép đáp cả "bác không biết" thì cách đếm sai ở chỗ nào? Và bù lại thì được lợi gì?
3. Vì sao cái bảng trên tường không cần cột cho Fyr? Nếu cả bảy đảo, đảo nào cũng nhận điện từ một đảo khác, thì hỏng ở đâu?

::: {.answers}
**Lời giải.**

1. Tám đảo thì đủ, vì $2^3=8$ cho mỗi đảo một lá riêng, và chia đôi thì được 8, 4, 2, 1. Chín đảo thì không, vì chỉ có tám lá cho chín đảo.
2. Khi ấy mỗi câu hỏi có ba cách trả lời, nên sau $d$ lượt có đến $3^d$ lá, nhiều hơn trước. Nhưng chỉ có lợi nếu câu trả lời thứ ba cho biết điều gì đó về con số. Một câu trả lời muốn nói lúc nào cũng được, chẳng cần lý do, thì không cho biết gì cả.
3. Fyr tự làm ra điện nên không nhận từ ai. Nếu cả bảy đảo đều nhận từ đảo khác thì cứ hỏi ngược lên mãi không bao giờ hết. Mà chỉ có bảy đảo, nên sẽ có lúc quay lại một đảo đã qua. Thế là hoặc có một vòng, hoặc có hai đảo chỉ sang nhau, và chẳng có điện nào từ ngoài vào.
:::

## Ghi chú lịch sử

**Những tam giác trong thư.** Ngày 4 tháng 9 năm 1751, Leonhard Euler viết thư cho người bạn Christian Goldbach về một câu đố. Có bao nhiêu cách cắt một đa giác thành các tam giác bằng những đường chéo không cắt nhau? Ông ghi ra các số cho đến 1430. Đó chính là các số đếm kế hoạch hỏi của ta. Cuối những năm 1750, ông giao bài toán cho Johann Segner, và năm 1758 Segner công bố một quy tắc tính mỗi số từ các số đứng trước, giống như ta đã làm ở gốc. Segner tính nhầm ở số 742 900, vì thế các số sau của ông cũng sai theo, và Euler đã sửa lại. Tên gọi là lấy theo Eugène Catalan, người viết về các số này vào thế kỷ 19.

*Nguồn: Igor Pak, "History of Catalan Numbers", arxiv.org/abs/1408.5711, truy cập ngày 31 tháng 12 năm 2026.*
